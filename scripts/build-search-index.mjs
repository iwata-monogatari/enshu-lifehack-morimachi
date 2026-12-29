// data/topics_master.json（title/aliases/needs/department/audience の手動管理データ）から
// 本文冒頭リードと最終確認日を実ページHTMLから抽出し、検索用の search-index.json を生成する。
// 本文全文は含めない（意図的）。実行: node scripts/build-search-index.mjs
//
// 改修指示書 9.1「検索辞書」/ 9.2「検索結果表示」に対応:
//   aliases（日常語・表記ゆれ）, needs（困りごとの文章）, department（担当課）,
//   audience（対象者）, keyword（主検索語）, summary（1行の結論）, kind（種別）,
//   verified（最終確認日）
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const LEAD_MAX_CHARS = 300;

function stripTags(html) {
  return html
    .replace(/<[^>]+>/g, '')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/\s+/g, ' ')
    .trim();
}

function pageFilePath(href) {
  if (href === '/') return path.join(ROOT, 'index.html');
  return path.join(ROOT, href.replace(/^\//, '').replace(/\/$/, ''), 'index.html');
}

function readPage(href) {
  const filePath = pageFilePath(href);
  if (!fs.existsSync(filePath)) return null; // 未公開・統合済みは検索対象外
  return fs.readFileSync(filePath, 'utf8');
}

function extractLead(html, href) {
  const m = html.match(/<p class="lead">([\s\S]*?)<\/p>/);
  if (!m) {
    console.warn(`[warn] leadが見つかりません（空扱い）: ${href}`);
    return '';
  }
  return stripTags(m[1]).slice(0, LEAD_MAX_CHARS);
}

function extractVerified(html) {
  const m = html.match(/最終確認日[：:]\s*(\d{4}-\d{2}-\d{2})/);
  return m ? m[1] : '';
}

function extractMeta(html, pattern) {
  const match = html.match(pattern);
  return match ? stripTags(match[1]) : '';
}

// 検索結果に出す種別ラベル（改修指示書 9.2）
function kindOf(topic) {
  const href = topic.href;
  if (href.startsWith('/fudosan/')) return '民間サービス・富士ヶ丘サービス';
  if (href === '/updates/') return '更新情報';
  if (href.startsWith('/for/')) return '目的別ガイド';
  if (href.startsWith('/shrine/') || href.startsWith('/temple/')) return '地域情報';
  if (href === '/kurashi-calendar/' || href.startsWith('/tools/') || href.startsWith('/checklist/')) return 'ツール';
  if (href.startsWith('/questions/')) return 'よくある質問';
  if (href.startsWith('/blog/')) return '読み物';
  if (href.startsWith('/about/') || href.startsWith('/terms/')) return 'サイト情報';
  if (topic.hub === 'enjoy') return '地域情報';
  if (/相談|悩み|不安|困っ/.test(topic.intent || '')) return '相談';
  return '手続きガイド';
}

// 1行の結論（改修指示書 9.2）。intent があればそれを、無ければリード先頭文を使う。
function summaryOf(topic, lead) {
  if (topic.intent) return topic.intent;
  const first = (lead || '').split(/(?<=。)/)[0] || '';
  return first.slice(0, 60);
}

function main() {
  const topicsMaster = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/topics_master.json'), 'utf8'));
  // /tools/ と /checklist/ は固有の出典を持たない集約ページなので topics_master とは別台帳で管理する。
  const auxPages = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/aux-pages.json'), 'utf8'));
  const questionPages = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/questions.json'), 'utf8'));
  const expansionPages = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/search-expansion-pages.json'), 'utf8'));
  const phase1Path = path.join(ROOT, 'data/seo-phase1-publication.json');
  const phase1Pages = fs.existsSync(phase1Path) ? JSON.parse(fs.readFileSync(phase1Path, 'utf8')) : [];
  const fullPath = path.join(ROOT, 'data/seo-full-publication.json');
  const fullPages = fs.existsSync(fullPath) ? JSON.parse(fs.readFileSync(fullPath, 'utf8')) : [];
  const fullLedgerPath = path.join(ROOT, 'data/seo-implementation-200.json');
  const fullLedger = fs.existsSync(fullLedgerPath) ? JSON.parse(fs.readFileSync(fullLedgerPath, 'utf8')) : [];
  const phase4Path = path.join(ROOT, 'data/seo-phase4-publication.json');
  const phase4Pages = fs.existsSync(phase4Path) ? JSON.parse(fs.readFileSync(phase4Path, 'utf8')) : [];
  const discoverPath = path.join(ROOT, 'data/discover-pages.json');
  const discoverPages = fs.existsSync(discoverPath) ? JSON.parse(fs.readFileSync(discoverPath, 'utf8')).pages : [];

  let mergedSkipped = 0;
  const baseIndex = [...topicsMaster, ...auxPages]
    .map((topic) => {
      // 統合済み（301）のページは検索候補に出さない
      if (topic.action === 'merge') {
        mergedSkipped++;
        return null;
      }
      const html = readPage(topic.href);
      if (html === null) return null;
      const lead = extractLead(html, topic.href);
      const aliases = topic.aliases || topic.synonyms || [];
      return {
        href: topic.href,
        icon: topic.icon,
        title: topic.title,
        category: topic.category,
        hub: topic.hub || '',
        kind: kindOf(topic),
        summary: summaryOf(topic, lead),
        keyword: topic.primary_keyword || '',
        aliases,
        needs: topic.needs || [],
        department: topic.department || [],
        audience: topic.audience || [],
        verified: extractVerified(html),
        lead,
      };
    })
    .filter(Boolean);

  const questionIndex = questionPages.map((question) => {
    const html = readPage(question.href);
    if (html === null) return null;
    return {
      href: question.href,
      icon: question.icon || '💬',
      title: question.question,
      category: question.category || '質問',
      hub: question.hub || '',
      kind: 'よくある質問',
      summary: question.answer.slice(0, 90),
      keyword: question.keyword || '',
      aliases: [question.context, ...(question.needs || [])].filter(Boolean),
      needs: question.needs || [],
      department: [],
      audience: question.audience || [],
      verified: question.verified_date || '',
      lead: extractLead(html, question.href),
    };
  }).filter(Boolean);
  const expansionIndex = expansionPages.map((page) => {
    const html = readPage(page.href);
    if (html === null) return null;
    return {
      href: page.href,
      icon: '🧭',
      title: page.title,
      category: '検索意図別ガイド',
      hub: page.href.includes('/living-soon/') ? 'procedures' :
        page.href.includes('/housing/') ? 'property' : 'trouble',
      kind: page.href.includes('/living-soon/') ? '地域情報' : '手続きガイド',
      summary: page.conclusion.slice(0, 90),
      keyword: page.title.split('｜')[0],
      aliases: [page.audience, ...page.faq.map((row) => row.q)],
      needs: page.steps,
      department: [page.window],
      audience: [page.audience],
      verified: extractVerified(html),
      lead: extractLead(html, page.href),
    };
  }).filter(Boolean);
  const existingHrefs = new Set([...baseIndex, ...questionIndex, ...expansionIndex].map((item) => item.href));
  const phase1Index = phase1Pages.map((page) => {
    if (existingHrefs.has(page.url)) return null;
    const html = readPage(page.url);
    if (html === null) return null;
    const lead = extractLead(html, page.url);
    const title = extractMeta(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i) || page.proposed_title_h1;
    const description = extractMeta(html, /<meta\s+name="description"\s+content="([^"]*)"/i);
    return {
      href: page.url,
      icon: '🧭',
      title,
      category: '検索意図別ガイド',
      hub: page.url.startsWith('/food/') || page.url.startsWith('/events/') ? 'enjoy' : '',
      kind: page.url.startsWith('/life/') ? '手続きガイド' : '地域情報',
      summary: description.slice(0, 90),
      keyword: page.primary_keyword || '',
      aliases: [page.primary_keyword, page.proposed_title_h1].filter(Boolean),
      needs: [],
      department: [],
      audience: [],
      verified: extractVerified(html) || page.fact_checked_at || '',
      lead,
    };
  }).filter(Boolean);
  const allExistingHrefs = new Set([...existingHrefs, ...phase1Index.map((item) => item.href)]);
  const fullIndex = fullPages.map((page) => {
    if (allExistingHrefs.has(page.url)) return null;
    const html = readPage(page.url);
    if (html === null) return null;
    const title = extractMeta(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i) || page.title;
    const description = extractMeta(html, /<meta\s+name="description"\s+content="([^"]*)"/i);
    const aliases = fullLedger.filter((row) => row.final_url === page.url).map((row) => row.target_query);
    return {
      href: page.url, icon: '🧭', title, category: '森町テーマ別ガイド', hub: '', kind: '地域情報',
      summary: description.slice(0, 90), keyword: title.split('｜')[0], aliases,
      needs: aliases, department: [], audience: [], verified: extractVerified(html) || page.fact_checked_at || '',
      lead: extractLead(html, page.url),
    };
  }).filter(Boolean);
  const phase4ExistingHrefs = new Set([...allExistingHrefs, ...fullIndex.map((item) => item.href)]);
  const phase4Index = phase4Pages.filter((page) =>
    page.publish_ready === true &&
    page.human_reviewed === true &&
    page.source_validation === 'verified' &&
    page.uniqueness_validation === 'verified' &&
    page.visual_validation === 'verified'
  ).map((page) => {
    if (phase4ExistingHrefs.has(page.url)) return null;
    const html = readPage(page.url);
    if (html === null) return null;
    const title = extractMeta(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i) || page.title;
    const description = extractMeta(html, /<meta\s+name="description"\s+content="([^"]*)"/i);
    const lead = extractLead(html, page.url);
    return {
      href: page.url,
      icon: '🧭',
      title,
      category: page.category || '森町テーマ別ガイド',
      hub: page.url.startsWith('/life/') ? 'procedures' : page.url.includes('/property/') || page.url.includes('/inheritance/') ? 'property' : 'enjoy',
      kind: page.url.startsWith('/life/') ? '手続きガイド' : '地域情報',
      summary: description.slice(0, 90),
      // 総合・親ページを短語検索の上位に保ち、第4期の細分ページは
      // 固有タイトルで検索されたときに見つかるよう過剰な加点を避ける。
      keyword: title.replace(/[｜|].*$/, ''),
      aliases: [title.replace(/[｜|].*$/, ''), ...(page.search_aliases || [])],
      needs: page.search_intent ? [page.search_intent] : [],
      department: [],
      audience: [],
      verified: page.generated_at || '',
      lead: '',
    };
  }).filter(Boolean);
  const discoverIndex = discoverPages.filter((page) =>
    page.status === 'published' &&
    page.editor_reviewed === true &&
    page.publish_ready === true &&
    page.source_validation === 'verified' &&
    page.uniqueness_validation === 'verified' &&
    page.visual_validation === 'verified'
  ).map((page) => ({
    href: `/discover/${page.slug}/`,
    icon: '📚',
    title: page.title,
    category: page.category_label,
    hub: 'enjoy',
    kind: '読み物',
    summary: page.direct_answer.slice(0, 90),
    keyword: page.primary_keyword,
    aliases: page.secondary_keywords,
    needs: [page.intent],
    department: [],
    audience: page.audience || [],
    verified: page.fact_checked_at,
    lead: page.lead.slice(0, LEAD_MAX_CHARS),
  }));
  // Editorial entries opt in through their ledger so existing guide records stay unchanged.
  const blogPosts = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/blog-posts.json'), 'utf8')).posts;
  const blogIndex = blogPosts.filter((post) => post.search_index === true).map((post) => {
    const href = `/blog/${post.slug}/`;
    const html = readPage(href);
    if (!html || /<meta\b[^>]*name="robots"[^>]*content="[^"]*noindex/i.test(html)) return null;
    return {
      href, icon: '✍️', title: post.title, category: '暮らしの読み物',
      hub: 'enjoy', kind: '読み物', summary: post.description.slice(0, 90),
      keyword: post.query || post.title.split('｜')[0], aliases: post.search_aliases || [],
      needs: [post.query || post.title], department: [], audience: [],
      date: post.date, verified: post.modified || post.date, lead: post.description.slice(0, LEAD_MAX_CHARS),
    };
  }).filter(Boolean);
  const searchIndex = [...baseIndex, ...questionIndex, ...expansionIndex, ...phase1Index, ...fullIndex, ...phase4Index, ...discoverIndex, ...blogIndex];

  // 日常の言い回しは、公開済みの案内にだけ紐付ける。
  const hasWinterGuide = readPage('/updates/')?.includes('id="winter-2026"');
  const shortcuts = new Map([
    ['/life/start-living/how-to-garbage/', ['ごみ出し', 'ごみ収集日', 'ごみ収集カレンダー', 'ごみの日程', 'ごみ分別', 'ごみ収集', '燃えるごみ']],
    ['/life/start-living/bulky-garbage-dropoff/', ['ごみ持込', '粗大ごみ持ち込み']],
    ['/life/health-medical/night-holiday-medical/', ['休日当番医', '当番医', '休日診療所', '夜間救急', '休日の病院', '救急外来']],
    ['/life/start-living/certificates/', ['住民票の取り方', '住民票を取りたい', 'じゅうみんひょう']],
    ['/life/housing/close-parents-house/', ['実家じまい', '実家仕舞い', '実家をどうする', '実家の整理', '親の家をどうする']],
    ['/for/family/', ['帰省の準備', '帰省前', '帰省実家', '親の家が心配']],
    ['/life/family-grow/parenting-support/', ['子育て', '子育て相談']],
    ['/life/housing/vacant-house/', ['空き家バンク', '空き家補助金']],
    ['/fudosan/sell/', ['実家の売却相談', '実家を売りたい', '家の査定', '土地の売却相談', '空き家の売却相談']],
    ['/updates/', hasWinterGuide ? ['年末年始ごみ', 'ごみ年末年始', '年末ごみ持ち込み', '年末年始ごみ持ち込み', '年末年始休館', '年末年始のごみ', '年末年始', 'クリスマス', '年末年始イベント', '年末年始のイベント', '正月イベント', '大晦日', '除夜の鐘', '餅焼き', '大洞院マルシェ', 'イルミネーション', '田遊祭', '田遊び祭', '新春書展', '絵手紙教室', '藤江勝太郎特別展'] : []],
  ]);
  for (const page of searchIndex) {
    if (shortcuts.has(page.href)) {
      page.aliases = [...new Set([...page.aliases, ...shortcuts.get(page.href)])];
    }
    if (page.href === '/life/start-living/how-to-garbage/') {
      page.needs = [...new Set([...page.needs, 'ごみ収集日を調べたい'])];
    }
    if (page.href === '/updates/' && hasWinterGuide) {
      page.title = '森町の年末年始イベント・休館とごみの持ち込み（2026〜2027年）';
      page.summary = '大洞院の除夜の鐘・餅焼き、小國神社の田遊祭、文化会館のイルミネーションの日時と会場。初詣バス、休館・ごみ搬入の案内もあります。';
    }
  }

  const outPath = path.join(ROOT, 'search-index.json');
  const json = JSON.stringify(searchIndex);
  fs.writeFileSync(outPath, json);

  const dictFields = searchIndex.reduce(
    (sum, t) => sum + t.aliases.length + t.needs.length + t.department.length + t.audience.length,
    0
  );

  console.log(`生成完了: ${outPath}`);
  console.log(`項目数: ${searchIndex.length}（統合により除外: ${mergedSkipped}）`);
  console.log(`辞書エントリ数（別名・困りごと・担当課・対象者）: ${dictFields}`);
  console.log(`ファイルサイズ: ${(json.length / 1024).toFixed(1)} KB`);

  const thin = searchIndex.filter((t) => t.aliases.length + t.needs.length < 3);
  if (thin.length) {
    console.log(`[warn] 辞書が薄いページ ${thin.length} 件:`);
    thin.slice(0, 15).forEach((t) => console.log(`  ${t.href}`));
  }
}

main();
