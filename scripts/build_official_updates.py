#!/usr/bin/env python3
"""Publish reviewed updates without advancing whole-article verification dates."""
import json
import re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- OFFICIAL-UPDATES:START -->', '<!-- OFFICIAL-UPDATES:END -->'
STYLE = '<link rel="stylesheet" href="/assets/official-updates.css?v=20261008">'


def source_link(e):
    if e.get('source_unavailable'):
        return '<span>当時の公式ページは削除されています（2026年11月11日確認）</span>'
    return f'<a href="{esc(e["source_url"])}" target="_blank" rel="noopener" data-track-click="official_link_click">森町公式の案内を確認</a>'


def item(e, related=False, collection_date=None):
    more = f'<p><a href="{esc(e["pages"][0])}">関連ガイドで手順を確認する →</a></p>' if related and e['pages'] else ''
    heading = f'<h3>{esc(e["title"])}</h3>' if related else f'<p class="official-update-label"><strong>{esc(e["title"])}</strong></p>'
    recheck = (f'<p class="mini">この項目の追加確認日：<time datetime="{esc(e["checked_at"])}">{esc(e["checked_at"])}</time>（他の項目・ページ全体の確認日とは別です）</p>' if collection_date and e["checked_at"] != collection_date else "")
    return (f'<section class="official-update-item" id="update-{esc(e["id"])}">'
            f'{heading}<p>{esc(e["summary"])}</p>'
            f'<p class="mini">公式更新日：<time datetime="{e["source_updated"]}">{e["source_updated"]}</time> ／ '
            f'{source_link(e)}</p>{recheck}{more}</section>')


def seasonal_section(doc):
    seasonal = doc.get('seasonal')
    if not seasonal:
        return ''
    def seasonal_link(label, href):
        return f'<a href="{esc(href, quote=True)}">{esc(label)}</a>'
    groups, jumps = [], []
    for group in seasonal['groups']:
        if group.get('label'):
            jumps.append(seasonal_link(group['label'], '#' + group['id']))
        rows = []
        for row in group['entries']:
            links = ''.join(seasonal_link(label, href) for label, href in row['links'])
            where = f'<p class="venue">{esc(row["place"])}</p>' if row.get('place') else ''
            when = f'<p class="when">{esc(row["when"])}<span>{esc(row["hours"])}</span></p>' if row.get('when') else ''
            figure = photo_class = ''
            if preview := row.get('preview'):
                photo_class = ' class="with-photo"'
                figure = (f'<figure><a href="{esc(preview["url"])}">'
                          f'<img src="{esc(preview["thumbnail"])}" alt="{esc(preview["alt"])}" '
                          'width="600" height="250" loading="lazy" decoding="async">'
                          f'<small>{esc(preview["title"])} ↗</small></a></figure>')
            elif photo := row.get('photo'):
                photo_class = ' class="with-photo"'
                figure = (f'<figure><img src="{esc(photo["src"])}" alt="{esc(photo["alt"])}" '
                          'width="480" height="320" loading="lazy" decoding="async">'
                          f'<figcaption>大洞院の{esc(photo["subject"])}（2012年12月1日）<br>'
                          f'<a href="{esc(photo["source"])}">nubobo「紅葉 - 大洞院」</a>（Flickr）'
                          ' ／ <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>'
                          ' ／ 縮小・WebP変換</figcaption></figure>')
            rows.append(f'<li id="{esc(row["id"])}"{photo_class}>{when}<div><h3>{esc(row["title"])}</h3>{where}'
                        f'<p>{esc(row["summary"])}</p><p class="sources">{links}</p></div>{figure}</li>')
        heading = f'<h2 id="{esc(group["id"])}">{esc(group["title"])}</h2>'
        body = '<ul class="winter-list">' + ''.join(rows) + '</ul>'
        if group.get('archive'):
            groups.append(f'<details id="{esc(group["id"])}"><summary>{esc(group["title"])}</summary>{body}</details>')
        else:
            groups.append(heading + body)
    jumps.append(seasonal_link('初詣・初売り', '/life/play-out/hatsumode-hatsuuri-2027/'))
    date = esc(seasonal['events_checked_at'])
    title, sep, years = seasonal['title'].partition('（')
    year_label = f'<span>{esc(sep + years)}</span>' if sep else ''
    return (f'<section id="winter-2026" aria-labelledby="winter-2026-title">'
            f'<h1 id="winter-2026-title">{esc(title)}{year_label}</h1><p class="lead">{esc(seasonal["intro"])}</p>'
            f'<p class="mini">イベント情報は<time datetime="{date}">{date[:4]}年{int(date[5:7])}月{int(date[8:])}日</time>に確認。お出かけ前に各主催者の最新案内をご覧ください。</p>'
            f'<nav aria-label="年末年始の案内">{"".join(jumps)}</nav>'
            + ''.join(groups)
            + f'<p class="mini">休館・ごみとクリスマス行事の確認日　{esc(seasonal["checked_at"])}</p></section>')


def main():
    doc = json.loads((ROOT/'data/official-updates.json').read_text(encoding='utf-8'))
    date, entries = doc['checked_at'], doc['entries']
    targets = {}
    for e in entries:
        for href in e['pages']:
            targets.setdefault(href, []).append(e)
    for href, rows in targets.items():
        path = ROOT / href.strip('/') / 'index.html'
        html = path.read_text(encoding='utf-8')
        block = (START + '<section class="official-updates" aria-labelledby="official-update-title">'
                 f'<p id="official-update-title" class="official-update-heading"><strong>公式情報の更新を確認しました（{date}）</strong></p>'
                 '<p class="mini">以下は今回確認した更新事項です。ページ末尾の最終確認日は、既存情報全体を確認した日を示しています。</p>'
                 + ''.join(item(e, collection_date=date) for e in rows)
                 + '<p><a href="/updates/">今回確認した更新情報の一覧 →</a></p></section>' + END)
        if START in html:
            html = re.sub(re.escape(START)+'.*?'+re.escape(END), lambda _: block, html, flags=re.S)
        else:
            pos = html.index('</section>', html.index('<main')) + len('</section>')
            html = html[:pos] + block + html[pos:]
        if STYLE not in html: html = html.replace('</head>', STYLE+'</head>')
        path.write_text(html, encoding='utf-8')
    parts = {k:(ROOT/'parts'/f'{k}.html').read_text(encoding='utf-8') for k in ['head-css','header','footer']}
    desc = '静岡県森町公式サイトの更新を確認し、保育所・幼稚園・学童の申込み、公共施設予約、文化会館の申請期限、予防接種助成など暮らしに関わる変更を出典付きで整理します。'
    cards = ''.join(item(e, True, collection_date=date) for e in entries)
    seasonal = seasonal_section(doc)
    if seasonal:
        desc = '静岡県森町の2026年末〜2027年始のイベントを日付順に紹介。文化会館のイルミネーション、大洞院の除夜の鐘と餅焼き、小國神社の田遊祭、初詣バスの最終便、年末年始の休館やごみ搬入も確認できます。'
    review_heading = 'h2' if seasonal else 'h1'
    page_style = STYLE.replace('20261008', '20261229daitoin') if seasonal else STYLE
    html = f'''<!doctype html><html lang="ja"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(doc["seasonal"]["title"]) if seasonal else "森町公式情報の更新まとめ｜2026年10月確認"} | 森町ライフハック</title>
<meta name="description" content="{desc}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://morimachi.enshu-lifehack.com/updates/">
<!-- PART:head-css:START -->{parts['head-css']}<!-- PART:head-css:END -->{page_style}</head>
<body class="hub"><!-- PART:header:START -->{parts['header']}<!-- PART:header:END -->
<main><div class="wrap"><p class="breadcrumb"><a href="/">森町ライフハック</a> ／ 公式情報の更新まとめ</p>
{seasonal}
<section class="hero"><{review_heading}>森町公式情報の更新まとめ</{review_heading}>
<p class="lead">2026年10月8日に確認した、暮らしと手続きに関わる{len(entries)}件の更新情報です。</p>
<p>森町公式サイトを出典とする非公式の案内です。対象年度・申込期限・利用条件は、各項目の公式ページで最終確認してください。</p>
<p>確認日：<time datetime="{date}">{date}</time> ／ 終了した募集や催しも、確認時点の記録として掲載しています。</p></section>
<section aria-labelledby="reviewed-updates"><h2 id="reviewed-updates">今回確認した変更と新しい案内</h2><div class="official-update-list">{cards}</div></section>
<section><h2>確認の範囲</h2><p>公式サイトのサイトマップと前回の取得台帳を比較し、新しいページや更新候補から掲載内容に関わる情報を読み直しました。上の{len(entries)}項目を今回の掲載更新に反映しています。全公式ページの制度内容を一括して確認済みにしたものではありません。</p>
<p>同じ案内が複数のURLに掲載される場合があります。公開日・更新日と申込期間は別のものなので、期限は本文の記載を確認してください。</p></section>
</div></main><!-- PART:footer:START -->{parts['footer']}<!-- PART:footer:END --></body></html>'''
    (ROOT/'updates').mkdir(exist_ok=True)
    (ROOT/'updates/index.html').write_text(html, encoding='utf-8')
    print(f'Official updates: {len(entries)} entries, {len(targets)} existing pages')


if __name__ == '__main__': main()
