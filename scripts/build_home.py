# -*- coding: utf-8 -*-
"""トップページを生成する（抜本改修指示書 6 / 12.1 / 12.2 / 12.3）。

表示順は指示書 6.1 のとおり:
  1 サイト名と非公式表示  2 検索窓  3 緊急導線
  4 帰省・実家  5 6つの生活場面  6 よく使われる手続き・一覧
  7 状況別チェックリスト  8 町外向け案内・写真・新着  9 最新確認情報
  10 運営者・編集方針  11 必要な場合のみ事業相談導線

守ること:
  - 本文中のリンクは60以下（13カテゴリ全項目の展開表示をやめる）
  - 非公式である旨はファーストビュー内に1回だけ
  - 緊急導線には営業CTAを置かない

実行: python scripts/build_home.py
"""
from __future__ import annotations

import json
import re
import sys
from html import escape
from pathlib import Path
from build_outside_routes import home_section, CSS

ROOT = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")

CITY = json.loads((ROOT / "data" / "city.json").read_text(encoding="utf-8"))
HUBS = json.loads((ROOT / "data" / "hubs.json").read_text(encoding="utf-8"))
TOPICS = json.loads((ROOT / "data" / "topics_master.json").read_text(encoding="utf-8"))
SEARCH_PRIORITY = json.loads(
    (ROOT / "data" / "search-priority-pages.json").read_text(encoding="utf-8"))
SITE = CITY["site_url"].rstrip("/")
SITE_NAME = CITY["site_name"]
TODAY = "2026-08-06"
MORI_LP = "https://fudosan.atawi.link/areas/mori/"

PARTS = {
    name: (ROOT / "parts" / f"{name}.html").read_text(encoding="utf-8").strip()
    for name in ("header", "footer", "head-css")
}

DESCRIPTION = (
    "静岡県周智郡森町の住民票、税金、ごみ、子育て、介護、空き家、おくやみ、防災などを、"
    "暮らしの場面から探せる非公式生活ナビ。手続きの順番と森町公式の確認先を案内します。"
)

CHECKLISTS = [
    ("/checklist/moved-in/", "🏡", "森町に引っ越してきた", "転入届から水道・ごみ・犬の登録まで"),
    ("/checklist/married/", "💍", "結婚した", "婚姻届のあとに続く名義と住所の手続き"),
    ("/checklist/baby/", "👶", "子どもが生まれた", "出生届・児童手当・健診・保育園"),
    ("/checklist/job-change/", "💴", "転職した・退職した", "国民健康保険・国民年金・住民税"),
]

CATEGORY_INDEXES = [
    ("/records/", "🗒️", "確認記録", "制度・窓口・現地情報の確認記録から探す"),
    ("/guide/", "🚌", "交通・訪問ガイド", "移動手段や現地訪問の準備から探す"),
    ("/inheritance/", "🗂️", "相続と家", "相続人・登記・書類・家財の順に探す"),
    ("/vacant-house/", "🏚️", "空き家", "管理・修繕・空き家バンクから探す"),
    ("/land/", "🧭", "土地", "境界・道路・地目・土地利用から探す"),
    ("/farmland/", "🌾", "農地", "耕作・貸借・転用・相続から探す"),
    ("/property/", "🏠", "住宅・建物", "購入・改修・接道・災害リスクから探す"),
    ("/fudosan/", "🏘️", "不動産特集（買う・売る）", "森町で募集中の中古住宅と、売りたい方の相談先"),
    ("/agriculture/", "🍵", "農業・茶・森林", "農産物・茶畑・農道・森林から探す"),
    ("/forest/", "🌲", "山林", "境界・進入路・伐採・引継ぎから探す"),
    ("/business/", "🏪", "事業を始める", "開業場所・許認可・税・事業承継から探す"),
]

def esc(s: str) -> str:
    return escape(str(s or ""), quote=True)


def emergency_section() -> str:
    cards = "".join(
        f'<a class="urgent-card" href="{esc(e["href"])}">'
        f'<span class="urgent-icon" aria-hidden="true">{e["emoji"]}</span>'
        f'<span class="urgent-text"><span class="urgent-label">{esc(e["label"])}</span>'
        f'<span class="urgent-note">{esc(e["note"])}</span></span></a>'
        for e in HUBS["emergency_links"])
    return (
        '<section class="urgent" aria-labelledby="urgent-title">'
        '<h2 id="urgent-title" tabindex="-1">急いでいるとき</h2>'
        f'<div class="urgent-grid">{cards}</div>'
        '<p class="mini">命に関わるときは119番。この欄には広告・営業のご案内を表示しません。</p>'
        "</section>")


def hub_section() -> str:
    cards = "".join(
        f'<a class="hub-card" href="/hub/{h["slug"]}/">'
        f'<span class="hub-emoji" aria-hidden="true">{h["emoji"]}</span>'
        f'<span class="hub-text"><span class="hub-title">{esc(h["title"])}</span>'
        f'<span class="hub-desc">{esc(h["short"])}</span></span></a>'
        for h in HUBS["hubs"])
    return (
        '<section class="hubs" aria-labelledby="hubs-title">'
        '<h2 id="hubs-title">暮らしの場面から探す</h2>'
        '<p class="lead">近い場面を選ぶと、そこから必要な手続きのページへ進めます。</p>'
        f'<div class="hub-grid">{cards}</div></section>')


def frequent_section() -> str:
    items = "".join(
        f'<li><a href="{esc(f["href"])}">'
        f'<span class="freq-icon" aria-hidden="true">{f["emoji"]}</span>'
        f'{esc(f["label"])}</a></li>' for f in HUBS["frequent"])
    return ('<section class="frequent" aria-labelledby="freq-title">'
            '<h2 id="freq-title">よく使われる手続き</h2>'
            f'<ul class="freq-list">{items}</ul></section>')


def category_indexes_section() -> str:
    """主要な一覧ハブ10件へ、トップからクロール可能な導線を作る。"""
    cards = "".join(
        f'<a class="section-card" href="{esc(href)}">'
        f'<span class="section-emoji" aria-hidden="true">{emoji}</span>'
        f'<span class="section-body"><span class="section-title">{esc(label)}</span>'
        f'<span class="section-desc">{esc(note)}</span></span></a>'
        for href, emoji, label, note in CATEGORY_INDEXES
    )
    return (
        '<section class="category-indexes" aria-labelledby="category-indexes-title">'
        '<h2 id="category-indexes-title">主要カテゴリ・記事一覧</h2>'
        '<p class="lead">テーマ別の一覧から、関連する記事をまとめてたどれます。</p>'
        f'<div class="section-grid">{cards}</div></section>'
    )


def search_priority_section() -> str:
    """検索者がよく求める11ページへ、トップから直接たどれる入口を作る。"""
    cards = "".join(
        f'<a class="priority-search-card" href="{esc(item["href"])}">'
        f'<span class="priority-search-icon" aria-hidden="true">{item["emoji"]}</span>'
        f'<span><strong>{esc(item["label"])}</strong>'
        f'<small>{esc(item["description"])}</small></span></a>'
        for item in SEARCH_PRIORITY
    )
    return (
        '<section class="priority-search" aria-labelledby="priority-search-title">'
        '<h2 id="priority-search-title">森町でよく調べられること</h2>'
        '<p class="lead">知りたい言葉に近い項目を選ぶと、答え・計算・公式確認先へ直接進めます。</p>'
        f'<div class="priority-search-grid">{cards}</div></section>'
    )


def checklist_section() -> str:
    cards = "".join(
        f'<a class="section-card" href="{href}">'
        f'<span class="section-emoji" aria-hidden="true">{emoji}</span>'
        f'<span class="section-body"><span class="section-title">{esc(label)}</span>'
        f'<span class="section-desc">{esc(note)}</span></span></a>'
        for href, emoji, label, note in CHECKLISTS)
    return ('<section aria-labelledby="checklist-title">'
            '<h2 id="checklist-title">状況別チェックリスト</h2>'
            '<p class="lead">やることを順番に確認して、済んだものから消していけます。</p>'
            f'<div class="section-grid">{cards}</div></section>')


def database_section() -> str:
    cards = "".join(
        f'<a class="section-card" href="{esc(d["href"])}">'
        f'<span class="section-emoji" aria-hidden="true">{d["emoji"]}</span>'
        f'<span class="section-body"><span class="section-title">{esc(d["label"])}</span>'
        f'<span class="section-desc">{esc(d["note"])}</span></span></a>'
        for d in HUBS["databases"])
    return ('<section aria-labelledby="db-title">'
            '<h2 id="db-title">森町を知る・調べる</h2>'
            '<p class="lead">手続きではなく、森町そのものを調べるための資料とツールです。</p>'
            f'<div class="section-grid">{cards}</div></section>')


def freshness_section(stats: dict) -> str:
    extra = ""
    if stats["partial"]:
        extra += (f'<li><b>一部確認中：{stats["partial"]}件</b>'
                  "－ 国の制度と森町公式ページの記載に差があるなど、"
                  "追加の確認が必要なページです。該当ページに理由を書いています。</li>")
    if stats["needs_review"]:
        extra += (f'<li><b>再確認が必要：{stats["needs_review"]}件</b>'
                  "－ 確認日または公式出典が記録できていないページです。"
                  "確認済みとしては数えていません。</li>")
    return (
        '<section class="freshness" aria-labelledby="fresh-title">'
        '<h2 id="fresh-title">情報の確認状況</h2>'
        f'<p>サイト全体の公開ページは {stats["total_pages"]} 件です。'
        f'このうち、制度や手続きの確認状況を個別台帳で管理する暮らしページは {stats["pages"]} 件で、'
        f'{stats["verified"]} 件は、窓口名・電話番号・受付時間・費用・期限・必要書類・'
        f'公式リンクを確認したうえで最終確認日を表示しています'
        f'（{stats["oldest"]}〜{stats["latest"]}）。</p>'
        + (f"<ul>{extra}</ul>" if extra else "")
        + "<p>電話番号・受付時間・金額・期限は変わることがあります。"
        "各ページの公式リンクで最終確認してください。</p>"
        '<a class="btn" href="https://www.town.morimachi.shizuoka.jp/" target="_blank" '
        'rel="noopener" data-track-click="official_link_click">森町役場の公式サイトを見る</a>'
        '<p><a href="/life/play-out/hatsumode-hatsuuri-2027/">森町の初詣・初売り2027｜小國神社は駅前の無料駐車場からバスで →</a></p>'
        '<p><a href="/updates/#winter-2026">森町の年末年始イベント・休館とごみの持ち込み（2026〜2027年） →</a></p>'
        '<p><a href="/updates/">申込み・施設予約などの更新記録を見る（2026年10月8日確認） →</a></p>'
        "</section>")


def publisher_section() -> str:
    return (
        '<section class="publisher" aria-labelledby="pub-title">'
        '<h2 id="pub-title">運営者と編集方針</h2>'
        f"<p>{esc(SITE_NAME)}は、富士ヶ丘サービス株式会社（代表 大石浩之・宅地建物取引士）が運営する"
        "非公式の案内サイトです。行政機関ではありません。公式資料をもとに整理し、"
        "各ページに出典と最終確認日を表示しています。医療・法律・税務の専門判断は行いません。</p>"
        '<div class="pub-links">'
        '<a class="btn" href="/about/author/">執筆者と編集方針を見る</a>'
        '<a class="btn" href="https://morimachialb.atawi.link/creator/">森町懐かし写真館の作成者・大石浩之を知る</a>'
        '<a class="btn" href="/terms/">利用条件・免責・誤りのご連絡</a>'
        "</div></section>")


def consult_section() -> str:
    """運営会社の相談先と、森町だけの懐かし写真館を案内する。"""
    content = (ROOT / "parts/community-links.html").read_text(encoding="utf-8").strip()
    return "<!-- PART:community-links:START -->" + content + "<!-- PART:community-links:END -->"


def stats() -> dict:
    """記事台帳から集計する（修正指示書22）。件数をHTMLに直接書かない。

    「確認済み」に数えるのは review_status が verified のものだけ。
    partial（電話確認待ち・国と自治体で記載が食い違う）は別に数える。
    """
    ledger = json.loads((ROOT / "data" / "article-ledger.json").read_text(encoding="utf-8"))
    verified = [r for r in ledger if r["review_status"] == "verified"]
    partial = [r for r in ledger if r["review_status"] == "partial"]
    needs = [r for r in ledger if r["review_status"] == "needs_review"]
    dates = sorted(r["last_verified_at"] for r in verified if r["last_verified_at"])
    excluded = {".git", "_cache", "data", "docs", "reports", "scripts", "work"}
    public_indexes = [
        path for path in ROOT.rglob("index.html")
        if path.relative_to(ROOT).parts and path.relative_to(ROOT).parts[0] not in excluded
    ]
    return {
        "total_pages": len(public_indexes),
        "pages": len(ledger),
        "verified": len(verified),
        "partial": len(partial),
        "needs_review": len(needs),
        "latest": dates[-1] if dates else TODAY,
        "oldest": dates[0] if dates else TODAY,
    }


def winter_highlights() -> str:
    """詳細ページと同じ日程・時刻を使い、終了日の翌朝0時に各案内を下げる。"""
    data = json.loads((ROOT / "data" / "official-updates.json").read_text(encoding="utf-8"))
    events = {e["id"]: e for g in data["seasonal"]["groups"] for e in g["entries"]}
    picks = [
        ("winter-bell", "大洞院の除夜の鐘", "2027-01-01"),
        ("winter-mochi", "大洞院の餅焼きとマルシェ", "2027-01-04"),
        ("winter-taasobi", "小國神社の田遊祭", "2027-01-04"),
        ("winter-calligraphy", "森町書道会の新春書展", "2027-01-12"),
        ("winter-children", "おはなしぶらんこ・絵手紙教室", "2027-01-10"),
        ("winter-fujie", "藤江勝太郎特別展", "2027-01-18"),
    ]
    links = []
    credits = []
    for key, label, until in picks:
        event = events[key]
        date = re.sub(r"（[^）]*）", "", event["when"])
        hours = event["hours"]
        if key == "winter-fujie":
            hours += "（12・13日は休館、17日は16:00まで）"
        image = photo_class = ""
        if photo := event.get("photo"):
            photo_class = ' class="with-photo"'
            image = (f'<img src="{esc(photo["src"])}" alt="{esc(photo["alt"])}" '
                     'width="480" height="320" decoding="async">')
            credits.append(f'<a href="{esc(photo["source"])}">{esc(photo["subject"])}</a>')
        timing = f'data-until="{until}T00:00:00+09:00"'
        text = f'<b>{esc(date)}</b><strong>{esc(label)}</strong><span>{esc(hours)}</span>'
        if preview := event.get("preview"):
            # 公式oEmbedのサムネイルは提供元へのリンクに限定し、行事の詳細リンクと区別する。
            links.append(
                f'<div class="with-preview" {timing}>'
                f'<a class="preview-link" href="{esc(preview["url"])}" aria-label="{esc(preview["title"])}">'
                f'<img src="{esc(preview["thumbnail"])}" alt="{esc(preview["alt"])}" '
                'width="600" height="250" decoding="async" loading="lazy">'
                '<small>神社公式 ↗</small></a>'
                f'<a class="event-link" href="/updates/#{key}">{text}</a></div>'
            )
        else:
            links.append(f'<a{photo_class} href="/updates/#{key}" {timing}>{image}{text}</a>')
    return f"""<aside class="home-winter" aria-labelledby="winter-title" data-until="2027-01-18T00:00:00+09:00">
<h2 id="winter-title">年末年始のイベント <span>2026〜2027年</span></h2>
<div class="winter-shrine" data-until="2027-01-12T00:00:00+09:00">
<img src="/shrine/shrines/s4410001/oguni-shrine-main-hall-480.webp" width="480" height="360" alt="小國神社の拝殿">
<div class="shrine-info">
<h3>小國神社の初詣</h3>
<div class="shrine-hours" data-until="2027-01-02T00:00:00+09:00">
<div><b>ご祈祷受付</b><span>12/31 22:00〜1/1 19:00</span></div>
<div><b>お守り授与</b><span>12/31 22:30〜1/1 22:00</span></div>
</div>
<div class="shrine-hours" data-until="2027-01-04T00:00:00+09:00">
<div><b>ご祈祷受付</b><span>1/2・3　6:40〜18:30</span></div>
<div><b>お守り授与</b><span>1/2 6:40〜21:00<br>1/3 6:40〜20:30</span></div>
</div>
<div class="shrine-hours" data-until="2027-01-11T00:00:00+09:00">
<b>ご祈祷受付・お守り授与</b>
<div>1/4 7:00〜16:30　1/5〜10 8:00〜16:00</div>
</div>
</div>
<div class="shrine-links">
<a href="https://okunijinja.or.jp/goannai/3080.html/" aria-label="小國神社公式で日別の受付時間を見る">日別の受付時間 <span aria-hidden="true">↗</span></a>
<a href="/life/play-out/hatsumode-hatsuuri-2027/#local" aria-label="小國神社の初詣バス・駐車場（1月1日〜11日）">初詣バス・駐車場 <span aria-hidden="true">→</span></a>
</div>
</div>
<div class="winter-picks">{"".join(links)}</div>
<details class="winter-credits" data-until="2027-01-04T00:00:00+09:00">
<summary>大洞院の写真・出典（2012年撮影）</summary>
<p>「紅葉 - 大洞院」（{"・".join(credits)}）　撮影：nubobo（2012年12月1日、Flickr）<br>
<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>　縮小・WebP変換</p>
</details>
<div class="winter-more">
<a href="/updates/#winter-2026" data-track-click="home_winter_2026">全日程を見る <span aria-hidden="true">→</span></a>
<a href="/updates/#winter-life">休館・ごみの持ち込み</a>
</div>
</aside>"""


def build() -> str:
    st = stats()
    posts = json.loads((ROOT / 'data' / 'blog-posts.json').read_text(encoding='utf-8'))['posts']
    from home_latest_posts import latest_links as render_latest_links
    latest_links = render_latest_links(posts)
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="msvalidate.01" content="89725CAEB5FB57CDD61BB0739FB47025">
<title>静岡県森町ライフハック｜手続き・介護・空き家を困りごとから探す</title>
<meta name="description" content="{esc(DESCRIPTION)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<!-- PART:head-css:START -->{PARTS['head-css']}<!-- PART:head-css:END -->
<link rel="stylesheet" href="/assets/home-blog.css?v=20261026festival">
{CSS}
<link rel="stylesheet" href="/assets/search-tools.css?v=20260806a">
<link rel="stylesheet" href="/assets/home-guide.css?v=20261229taasobi">
</head>
<body class="hub home">
<!-- PART:header:START -->{PARTS['header']}<!-- PART:header:END -->
<main><div class="wrap">

{winter_highlights()}
<section class="hero" aria-labelledby="mori-heading">
<figure class="hero-visual">
<picture>
<source type="image/webp" sizes="(max-width: 720px) 100vw, 440px"
 srcset="/shrine/shrines/s4410001/oguni-shrine-pond-bridge-480.webp 480w, /shrine/shrines/s4410001/oguni-shrine-pond-bridge-800.webp 800w, /shrine/shrines/s4410001/oguni-shrine-pond-bridge-1200.webp 1200w">
<img src="/assets/img/hero-morimachi.svg" width="1600" height="460" fetchpriority="high" decoding="async"
 alt="遠州森町・小國神社の事待池にかかる朱色の橋と鎮守の森">
</picture>
<figcaption>小國神社・事待池</figcaption>
</figure>
<div class="hero-task">
<p class="eyebrow">静岡県周智郡森町<span>民間の暮らしガイド</span></p>
<h1 id="mori-heading">森町の手続き・相談先を探す</h1>
<p class="lead">手続きの順番と公式の確認先をご案内します。<b>森町公式サイトではありません。</b></p>
<div class="site-search">
<form class="search-row" role="search" action="/" method="get" aria-label="森町ライフハック内を検索">
<label class="sr-label" for="site-search-input" id="search-title">手続きや困りごとを入力</label>
<input id="site-search-input" name="q" type="search" list="search-examples" autocomplete="off" maxlength="100"
 placeholder="例：ごみの日、親の介護" enterkeyhint="search" aria-controls="search-results">
<button type="submit">探す</button>
</form>
<datalist id="search-examples"><option value="住民票"><option value="親が認知症"><option value="税金が払えない"><option value="空き家を相続した"><option value="ごみの日"><option value="夜に熱が出た"><option value="家族が亡くなった"></datalist>
<noscript><p>検索にはJavaScriptが必要です。下の項目からも探せます。</p></noscript>
</div>
</div>
</section>
<div class="search-results" id="search-results" aria-live="polite"></div>
<nav class="home-links" aria-label="よく使う暮らしの案内">
<a href="/life/start-living/how-to-garbage/">ごみの収集日</a>
<a href="/life/start-living/certificates/">住民票・戸籍</a>
<a href="/for/family/" data-track-click="outside_family_click">親の介護・実家</a>
<a class="to-urgent" href="#urgent-title">急ぎの相談先</a>
</nav>
{emergency_section()}

<section class="family-guide" aria-labelledby="family-title">
<h2 id="family-title">森町に実家がある方へ</h2>
<div class="family-steps">
<a href="/for/family/" data-track-click="outside_family_click"><strong>帰省前に家族で確認すること</strong><span>親の相談先、家の鍵、書類を整理する</span></a>
<a href="/life/housing/close-parents-house/" data-track-click="mori_jikka_hub_click"><strong>実家を残すか、手放すか</strong><span>名義・維持費・家族の希望を確かめる</span></a>
</div>
<p><span>運営会社の民間サービス</span><a href="/fudosan/sell/" data-track-click="home_mori_sell_click">富士ヶ丘サービスに実家・土地の売却を相談する <span aria-hidden="true">→</span></a></p>
</section>

{hub_section()}
{frequent_section()}
<details class="guide-list"><summary>よく調べられること<span>保育園・学区・水道料金など</span></summary>
{search_priority_section()}
</details>
<details class="guide-list"><summary>テーマ別の記事一覧<span>相続・空き家・土地・農業など</span></summary>
{category_indexes_section()}
</details>
<details class="guide-list"><summary>手続きのチェックリスト<span>転入・結婚・出産・転職</span></summary>
{checklist_section()}
</details>
<details class="guide-list"><summary>森町の施設・地域資料<span>写真館・神社・寺院・便利ツール</span></summary>
{database_section()}
</details>
{home_section()}
{(ROOT / "parts" / "photo-finder.html").read_text(encoding="utf-8")}
<div class="home-shortcuts" aria-label="読み物とよくある質問">
<a class="home-blog-shortcut" href="/blog/20261001-morimachi-jirogaki-chokubaijo/" data-track-click="home_jirogaki">
<span class="home-blog-shortcut-icon" aria-hidden="true">🏮</span>
<span><strong>次郎柿の直売所と販売時期</strong><small>秋の直売所3件と、予約・地方発送の確認先</small></span>
<span class="home-blog-shortcut-arrow" aria-hidden="true">→</span>
</a>
<a class="home-blog-shortcut" href="/discover/">
<span class="home-blog-shortcut-icon" aria-hidden="true">📚</span>
<span><strong>静岡県森町を深く知る200ガイド</strong><small>食・観光・交通・手続き・子育て・防災を、検索と分類から探せる</small></span>
<span class="home-blog-shortcut-arrow" aria-hidden="true">→</span>
</a>
<a class="home-blog-shortcut" href="/blog/">
<span class="home-blog-shortcut-icon" aria-hidden="true">✍️</span>
<span><strong>森町ブログ</strong><small>大石浩之が書く、森町の暮らしの記事</small></span>
<span class="home-blog-shortcut-arrow" aria-hidden="true">→</span>
</a>
<a class="home-blog-shortcut home-question-shortcut" href="/questions/">
<span class="home-blog-shortcut-icon" aria-hidden="true">💬</span>
<span><strong>森町の100の質問</strong><small>疑問から、答えと公式確認先を探す</small></span>
<span class="home-blog-shortcut-arrow" aria-hidden="true">→</span>
</a>
</div>

<section class="outside-entry" id="weekend-events" data-weekend-events="morimachi" aria-labelledby="weekend-events-title">
<h2 id="weekend-events-title">今週末のイベント</h2>
<p data-weekend-status aria-live="polite">最新の開催情報は下のイベント一覧からご確認ください。</p>
<ul data-weekend-list></ul>
<p data-until="2027-01-18T00:00:00+09:00"><a href="/updates/#winter-2026">森町の年末年始イベントを日付順に見る →</a></p>
<p><a href="https://enshu-lifehack.com/weekend-events/#morimachi">遠州の週末イベント</a> ／ <a href="/events/annual-calendar/">森町の年間イベントカレンダー</a></p>
</section>
<script defer src="https://enshu-lifehack.com/weekend-events.js"></script>
<section class="home-blog-latest" aria-labelledby="home-blog-latest-title">
<h2 id="home-blog-latest-title">ブログの新着記事</h2>
<ul>{latest_links}</ul>
</section>

{freshness_section(st)}
{publisher_section()}
{consult_section()}
</div></main>
<script type="module" src="/assets/search-app.js?v=20261212"></script>
<!-- PART:footer:START -->{PARTS['footer']}<!-- PART:footer:END -->
</body></html>
"""


def main() -> None:
    html = build()
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    body = html[html.index("<main>"):html.index("<!-- PART:footer:START -->")]
    body_links = len(re.findall(r"<a ", body))
    total_links = len(re.findall(r"<a ", html))
    print("index.html を生成しました")
    print(f"  本文リンク数: {body_links}（目安60以下）")
    print(f"  ページ全体のリンク数（フッター含む）: {total_links}")
    if body_links > 60:
        print("  [warn] 本文リンクが60を超えています")


if __name__ == "__main__":
    main()
