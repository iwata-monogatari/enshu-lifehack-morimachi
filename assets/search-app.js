// サイト内検索の画面側。改修指示書 9.2「検索結果表示」/ 16.1「計測イベント」に対応。
// 検索結果には ページ名・1行の結論・対象者・種別・最終確認日 を表示する。
// 0件のときは「見つかりません」で終わらせず、近いページ・よく使う入口・送信ボタンを出す。
import { searchTopics, fallbackTopics, isConfident } from '/assets/search-core.mjs?v=20261212';

let indexPromise = null;
function loadIndex() {
  if (!indexPromise) {
    indexPromise = fetch('/search-index.json', { cache: 'no-cache' })
      .then(async (response) => {
        if (!response.ok) throw new Error('Search index unavailable');
        const rows = await response.json();
        if (!Array.isArray(rows) || !rows.length) throw new Error('Empty search index');
        return rows;
      })
      .catch((error) => {
        indexPromise = null;
        throw error;
      });
  }
  return indexPromise;
}

function escapeHtml(text) {
  return String(text == null ? '' : text).replace(/[&<>"']/g, (char) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  }[char]));
}

// 計測（改修指示書 16.1）。トラッカー未読込でも検索を止めない。
function track(name, detail) {
  try {
    if (typeof window.fujigaokaTrack === 'function') {
      window.fujigaokaTrack(name, detail || {});
    }
    document.dispatchEvent(new CustomEvent('lifehack:' + name, { detail: detail || {} }));
  } catch (e) {
    /* 計測の失敗で検索を止めない */
  }
}

// 検索語そのものは送らない。0件語の傾向を見るための形だけを渡す（16.2 個人情報の除去）。
function queryShape(value) {
  return {
    length: value.length,
    hasDigits: /\d/.test(value),
    hasSpace: /\s/.test(value),
  };
}

function resultItem(page) {
  const meta = [];
  if (page.kind) meta.push(`<span class="hit-kind">${escapeHtml(page.kind)}</span>`);
  if (page.audience && page.audience.length) {
    meta.push(`<span class="hit-audience">対象：${escapeHtml(page.audience.join('・'))}</span>`);
  }
  if (page.date) {
    meta.push(`<span class="hit-verified">掲載日 ${escapeHtml(page.date)}</span>`);
  } else if (page.verified) {
    meta.push(`<span class="hit-verified">最終確認日 ${escapeHtml(page.verified)}</span>`);
  }
  return `<li><a class="search-hit" href="${escapeHtml(page.href)}" data-search-hit="result">` +
    `<span class="result-ic" aria-hidden="true">${escapeHtml(page.icon)}</span>` +
    '<span class="hit-body">' +
    `<strong>${escapeHtml(page.title)}</strong>` +
    `<span class="hit-summary">${escapeHtml(page.summary || '')}</span>` +
    `<span class="hit-meta">${meta.join('')}</span>` +
    '</span>' +
    '<span class="hit-arrow" aria-hidden="true">›</span>' +
    '</a></li>';
}

// 0件時に必ず出す、よく使う入口（改修指示書 9.2）
const ALWAYS_OFFERED = [
  { href: '/hub/trouble/', icon: '🆘', label: '困った・緊急', note: '夜間診療・避難・詐欺・お金の相談' },
  { href: '/hub/procedures/', icon: '📄', label: '手続きしたい', note: '住民票・戸籍・税・ごみ・水道' },
  { href: '/hub/care/', icon: '👵', label: '親・介護', note: '介護の相談・要介護認定・施設探し' },
  { href: '/hub/property/', icon: '🏠', label: '家・土地', note: '空き家・相続・固定資産税' },
];

function nearItem(page, kind) {
  return `<li><a class="search-hit" href="${escapeHtml(page.href)}" data-search-hit="${kind}">` +
    `<span class="result-ic" aria-hidden="true">${escapeHtml(page.icon)}</span>` +
    `<span class="hit-body"><strong>${escapeHtml(page.title)}</strong>` +
    `<span class="hit-summary">${escapeHtml(page.summary || '')}</span></span></a></li>`;
}

function zeroResultHtml(query, near) {
  const nearHtml = near.length
    ? '<p class="mini">言葉が近いページです。</p><ul class="search-near">' +
      near.map((p) => nearItem(p, 'near')).join('') + '</ul>'
    : '';
  const offered = ALWAYS_OFFERED.map((o) =>
    `<li><a class="search-hit" href="${o.href}" data-search-hit="offered">` +
    `<span class="result-ic" aria-hidden="true">${o.icon}</span>` +
    `<span class="hit-body"><strong>${o.label}</strong>` +
    `<span class="hit-summary">${o.note}</span></span></a></li>`).join('');
  return `<h2>「${escapeHtml(query)}」に一致するページは見つかりませんでした</h2>` +
    nearHtml +
    '<p class="mini">こちらの入口から探すこともできます。</p>' +
    `<ul class="search-near">${offered}</ul>` +
    '<p class="search-request"><button type="button" class="btn" data-search-request>' +
    '検索で見つからなかったことを報告する</button></p>' +
    '<p class="search-request-thanks" hidden>ありがとうございました。今後のページ追加の参考にします。</p>';
}

let lastQuery = '';
let generation = 0;
let pendingInput;
const input = document.getElementById('site-search-input');
const resultsEl = document.getElementById('search-results');

function showResults(html, submitted) {
  resultsEl.innerHTML = '<div class="search-actions">' +
    '<button type="button" data-search-clear>検索をクリア</button>' +
    '<a href="#urgent-title">急ぎの相談先へ</a></div>' + html;
  if (submitted) {
    const heading = resultsEl.querySelector('h2');
    heading.tabIndex = -1;
    heading.focus({ preventScroll: true });
    resultsEl.scrollIntoView({ block: 'start' });
  }
}

async function runSearch(query, opts) {
  if (!resultsEl) return;
  clearTimeout(pendingInput);
  const job = ++generation;
  const value = (query || '').trim().slice(0, 100);
  if (!value) {
    resultsEl.replaceChildren();
    if (opts?.submitted) input.focus();
    return;
  }
  if (!indexPromise) resultsEl.textContent = '検索しています…';
  let items;
  try {
    items = await loadIndex();
  } catch {
    if (job !== generation) return;
    showResults('<h2>検索データを読み込めませんでした</h2>' +
      '<p>通信状態をご確認ください。下の項目からも探せます。</p>' +
      '<button type="button" data-search-retry>もう一度検索する</button>', opts?.submitted);
    return;
  }
  if (job !== generation) return;
  const scored = searchTopics(items, value);
  const matched = isConfident(scored) ? scored.filter((row) => row.strong > 0) : [];

  if (opts && opts.submitted) {
    track(matched.length ? 'site_search' : 'search_zero_result', queryShape(value));
  }
  lastQuery = value;

  if (!matched.length) {
    const near = scored.length ? scored.slice(0, 4) : fallbackTopics(items, value);
    showResults(zeroResultHtml(value, near), opts?.submitted);
    return;
  }
  showResults(
    `<h2>「${escapeHtml(value)}」の候補（${matched.length}件を表示）</h2>` +
    `<ul class="search-hits">${matched.map(resultItem).join('')}</ul>`,
    opts?.submitted);
}

function clearSearch() {
  input.value = '';
  runSearch('');
  input.focus();
  const url = new URL(location.href);
  if (url.searchParams.has('q')) {
    url.searchParams.delete('q');
    history.replaceState(history.state, '', url);
  }
}

// 終了後は日付付きの記録を「情報の確認状況」にだけ残す。
for (const notice of document.querySelectorAll('[data-until]')) {
  if (Date.now() >= Date.parse(notice.dataset.until)) notice.hidden = true;
}

if (input && resultsEl) {
  const initial = new URLSearchParams(location.search).get('q');
  if (initial) {
    input.value = initial.trim().slice(0, 100);
    runSearch(input.value, { submitted: true });
  }
  input.form.addEventListener('submit', (event) => {
    event.preventDefault();
    runSearch(input.value, { submitted: true });
  });
  function scheduleSearch(event) {
    ++generation;
    clearTimeout(pendingInput);
    if (event.isComposing) return;
    if (!input.value.trim()) runSearch('');
    else pendingInput = setTimeout(() => runSearch(input.value), 170);
  }
  input.addEventListener('compositionstart', () => {
    ++generation;
    clearTimeout(pendingInput);
  });
  input.addEventListener('compositionend', scheduleSearch);
  input.addEventListener('input', scheduleSearch);
  input.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && !event.isComposing) clearSearch();
  });
  resultsEl.addEventListener('click', (event) => {
    if (event.target.closest('[data-search-clear]')) return clearSearch();
    if (event.target.closest('[data-search-retry]')) {
      runSearch(input.value, { submitted: true });
      return;
    }
    const hit = event.target.closest('[data-search-hit]');
    if (hit) {
      track('search_result_click', {
        href: hit.getAttribute('href'),
        kind: hit.getAttribute('data-search-hit'),
      });
      return;
    }
    const request = event.target.closest('[data-search-request]');
    if (request) {
      track('search_request_page', queryShape(lastQuery));
      request.disabled = true;
      const thanks = resultsEl.querySelector('.search-request-thanks');
      if (thanks) thanks.hidden = false;
    }
  });
}
