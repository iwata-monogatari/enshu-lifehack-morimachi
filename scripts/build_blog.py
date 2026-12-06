#!/usr/bin/env python3
"""data/blog-posts.json から /blog/ の一覧ページを生成し、記事の体裁を検証する。

記事の実体(blog/<slug>/index.html)は手書き。本スクリプトは
  1. 台帳と実ファイルの突き合わせ
  2. 品質ゲート(04指示書A-4)の機械チェック
  3. 一覧ページの生成
を担当する。

品質ゲート(機械で見られる範囲):
  - 編集本文(post-editorial-body)が空白除外で5,000文字以上あるか
  - 出典セクション(post-sources)に森町公式リンクが2本以上あるか
  - 記事固有の編集挿絵 fig1.svg / fig2.svg があるか
  - 良い点・注文したい点・対案・大石の視点が本文にあるか
  - 著者表記(post-author)があるか(04決定8)
  - 表紙画像 cover.jpg または cover.svg があるか
  - タイトルの重複が無いか(02戦略編4-3の重複防止)
本文の内容が本当に一次情報かどうかは機械では判定できないため、最終判断は執筆者が行う。

使い方: python scripts/build_blog.py [--check]
"""
import argparse
import html
import json
import os
import re
import sys
from datetime import datetime, timezone
from email.utils import format_datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import author_profile  # noqa: E402
from growth_routes import group, index_intro

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "data", "blog-posts.json")
PARTS_DIR = os.path.join(ROOT, "parts")
BLOG_DIR = os.path.join(ROOT, "blog")
SITE = "https://morimachi.enshu-lifehack.com"
SITE_NAME = "森町ライフハック"
MIN_EDITORIAL_CHARS = 5000
BANNED_WORD = "\u653f\u7b56"

AXIS_LABEL = {
    "mon": "手続き・制度",
    "tue": "空き家・実家・相続",
    "wed": "寺社・歴史",
    "thu": "農地・山林・茶畑",
    "fri": "地区めぐり",
    "sat": "祭礼・イベント",
    "sun": "移住・暮らし・データ",
}


def load_parts():
    parts = {}
    for name in ("head-css", "header", "disclaimer", "footer"):
        with open(os.path.join(PARTS_DIR, "%s.html" % name), encoding="utf-8") as f:
            parts[name] = f.read().strip()
    return parts


def part_markup(name, content):
    return "<!-- PART:%s:START -->%s<!-- PART:%s:END -->" % (name, content, name)


def visible_chars(fragment):
    fragment = re.sub(r"<!--.*?-->", "", fragment, flags=re.S)
    fragment = re.sub(r"<(script|style)\b.*?</\1>", "", fragment, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", fragment))
    return len(re.sub(r"\s+", "", text))


HISTORICAL_RETIRED_CITATION_POSTS = frozenset({
    "20260917-nosagyo-hitorishigoto-renraku",
    "20260930-tomodake-kengaku-kyushi",
})


def official_source_urls(source_html, slug, reviewed):
    """Count archived evidence only for the two explicitly reviewed old records."""
    links = set(re.findall(r'href="(https://www\.town\.morimachi\.shizuoka\.jp/[^\"]+)"', source_html))
    if slug in HISTORICAL_RETIRED_CITATION_POSTS:
        retired = re.findall(r'data-retired-url="(https://www\.town\.morimachi\.shizuoka\.jp/[^\"]+)"', source_html)
        links.update(u for u in retired if reviewed.get(u, {}).get("mode") == "archive")
    return links


def audit(posts):
    """記事ごとの品質ゲート。問題があれば (slug, 理由) のリストを返す。"""
    problems = []
    with open(os.path.join(ROOT, "data", "external-link-repairs.json"), encoding="utf-8") as f:
        reviewed = json.load(f)["repairs"]
    seen_titles = {}
    for p in posts:
        slug = p["slug"]
        d = os.path.join(BLOG_DIR, slug)
        idx = os.path.join(d, "index.html")
        if not os.path.isfile(idx):
            problems.append((slug, "記事本体が無い: blog/%s/index.html" % slug))
            continue
        src = open(idx, encoding="utf-8").read()

        body = re.search(r'<div class="post-editorial-body">(.*?)</div>\s*<div class="action-grid">', src, re.S)
        if not body:
            problems.append((slug, "編集本文(post-editorial-body)が無い"))
        else:
            count = visible_chars(body.group(1))
            if count < MIN_EDITORIAL_CHARS:
                problems.append((slug, "編集本文が %d 文字。最低 %d 文字に未達" % (count, MIN_EDITORIAL_CHARS)))
            paragraph_count = len(re.findall(r"<p(?:\s|>)", body.group(1)))
            if paragraph_count < 35:
                problems.append((slug, "編集本文の段落が %d。35段落未満" % paragraph_count))
        m = re.search(r'<ul class="post-sources">(.*?)</ul>', src, re.S)
        source_html = m.group(1) if m else ""
        official_links = official_source_urls(source_html, slug, reviewed)
        if len(set(official_links)) < 2:
            problems.append((slug, "森町公式の出典が2本未満"))
        if "post-author" not in src:
            problems.append((slug, "著者表記(post-author)が無い"))
        if not any(os.path.isfile(os.path.join(d, name)) for name in ("cover.jpg", "cover.svg")):
            problems.append((slug, "表紙 cover.jpg / cover.svg が無い"))
        for number in (1, 2):
            fig_path = os.path.join(d, "fig%d.svg" % number)
            if not os.path.isfile(fig_path):
                problems.append((slug, "挿絵 fig%d.svg が無い" % number))
                continue
            fig_src = open(fig_path, encoding="utf-8").read()
            if 'data-illustration="mori-editorial"' not in fig_src:
                problems.append((slug, "fig%d.svg が森町編集挿絵仕様ではない" % number))
        for required in ("良い点", "注文したい点", "対案・結論", "大石の視点"):
            if required not in src:
                problems.append((slug, "必須セクション『%s』が無い" % required))
        if BANNED_WORD in src:
            problems.append((slug, "禁止語が本文・属性に含まれる"))
        if p["title"] in seen_titles:
            problems.append((slug, "タイトルが %s と重複" % seen_titles[p["title"]]))
        seen_titles[p["title"]] = slug

    # 台帳漏れの検知。blog/ に実体があるのに data/blog-posts.json へ載っていない
    # 記事は、本番で200を返しながら一覧・sitemap.xml・llms.txt のどこからも辿れない。
    # 2026-08-20 のマージ衝突の解消で5本の登録が消え、半月ほど気付けなかった。
    # 品質ゲートとは別の話なので公開は止めず、警告だけ出す。
    registered = {q["slug"] for q in posts}
    for name in sorted(os.listdir(BLOG_DIR)):
        if os.path.isdir(os.path.join(BLOG_DIR, name)) and name not in registered:
            print("[警告] blog/%s/ が台帳に無い。一覧・sitemap・llms.txt に載りません" % name)
    return problems


def build_index(posts, parts):
    items = []
    for p in sorted(posts, key=lambda x: x["date"], reverse=True):
        axis = AXIS_LABEL.get(p.get("axis"), "")
        badge = '<span class="post-axis">%s</span>' % html.escape(axis) if axis else ""
        items.append(
            ('<li class="post-item" data-topic="' + group(p) + '">') +
            '<a class="post-item-link" href="/blog/%s/">'
            '<span class="post-item-date"><time datetime="%s">%s</time></span>'
            "%s"
            '<span class="post-item-title">%s</span>'
            '<span class="post-item-desc">%s</span>'
            "</a></li>"
            % (
                p["slug"],
                p["date"],
                p["date"].replace("-", "."),
                badge,
                html.escape(p["title"]),
                html.escape(p["description"]),
            )
        )

    lead = "静岡県周智郡森町（遠州森町）の暮らし・手続き・空き家・寺社について、公表情報を確認しながら書いています。"
    index_title = "森町ブログ｜暮らし・空き家・交通・文化を一次情報で解説"
    index_image = SITE + "/blog/20260823-koko-tsugaku-shugaku-shienkin/cover.jpg"
    controls = '''<section id="mg-controls" class="mg-controls" aria-label="ブログを絞り込む" hidden>
<label for="mg-search">記事を言葉で探す</label><input id="mg-search" type="search" placeholder="例：次郎柿、移住、実家" autocomplete="off"><button type="button" id="mg-clear">検索を解除</button>
<div class="mg-filters" aria-label="記事のテーマ"><button type="button" data-filter="all" aria-pressed="true">すべて</button><button type="button" data-filter="outings" aria-pressed="false">季節のお出かけ</button><button type="button" data-filter="living" aria-pressed="false">森町で暮らす</button><button type="button" data-filter="family" aria-pressed="false">親・実家・空き家</button></div><p id="mg-count" class="mg-count" role="status" aria-live="polite"></p></section>'''
    body = index_intro() + controls + '<h2 id="articles">記事一覧</h2><ul class="post-list">%s</ul>' % "".join(items)
    body += '<p id="mg-empty" class="mg-empty" hidden>該当する記事がありません。言葉を短くするか、テーマを「すべて」にしてお探しください。</p><button type="button" id="mg-more" class="mg-more" hidden>次の24件を見る</button>'

    return (
        '<!doctype html><html lang="ja"><head>\n'
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>%s</title>\n"
        '<meta name="description" content="%s">\n'
        '<link rel="canonical" href="%s/blog/">\n'
        '<meta property="og:type" content="website"><meta property="og:site_name" content="%s">'
        '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
        '<meta property="og:url" content="%s/blog/"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">\n'
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"静岡県森町ライフハック","item":"https://morimachi.enshu-lifehack.com/"},{"@type":"ListItem","position":2,"name":"ブログ","item":"https://morimachi.enshu-lifehack.com/blog/"}]}</script>\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="alternate" type="application/rss+xml" title="森町ライフハック ブログ" href="/feed.xml">\n'
        "%s\n</head><body>\n%s\n%s\n"
        '<main id="main"><div class="wrap">\n'
        '<p class="breadcrumb"><a href="/">%s</a> ／ ブログ</p>\n'
        '<section class="hero"><div class="hero-visual"><h1><span aria-hidden="true">📝</span> ブログ</h1></div>'
        '<div class="hero-body"><p class="lead">%s</p></div></section>\n'
        "%s\n</div></main>\n%s\n</body></html>\n"
    ) % (
        index_title, lead, SITE, SITE_NAME, index_title, lead, SITE, index_image,
        part_markup("head-css", parts["head-css"]),
        part_markup("header", parts["header"]),
        part_markup("disclaimer", parts["disclaimer"]),
        SITE_NAME, lead, body,
        part_markup("footer", parts["footer"]),
    )


def build_feed(posts):
    items = []
    for p in sorted(posts, key=lambda x: (x["date"], x["slug"]), reverse=True):
        url = "%s/blog/%s/" % (SITE, p["slug"])
        published = datetime.strptime(p["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
        items.append(
            "<item><title>%s</title><link>%s</link><guid isPermaLink=\"true\">%s</guid>"
            "<pubDate>%s</pubDate><description>%s</description></item>"
            % (html.escape(p["title"]), url, url, format_datetime(published), html.escape(p["description"]))
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel><title>森町ライフハック ブログ</title>'
        '<link>%s/blog/</link><description>静岡県周智郡森町の暮らし・手続き・空き家を一次情報で整理するブログ</description>'
        '<language>ja</language><lastBuildDate>%s</lastBuildDate>%s</channel></rss>\n'
        % (SITE, format_datetime(max(datetime.strptime(p["date"], "%Y-%m-%d") for p in posts).replace(tzinfo=timezone.utc)), "".join(items))
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    with open(LEDGER, encoding="utf-8-sig") as f:
        posts = json.load(f)["posts"]

    problems = audit(posts)
    if problems:
        print("品質ゲート未達 %d 件:" % len(problems))
        for slug, why in problems:
            print("  %s: %s" % (slug, why))
        print("→ 一覧は生成しません。記事を直してから再実行してください。")
        return 1

    parts = load_parts()
    html_out = build_index(posts, parts)
    out = os.path.join(BLOG_DIR, "index.html")
    os.makedirs(BLOG_DIR, exist_ok=True)
    if not args.check:
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write(html_out)
        with open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8", newline="") as f:
            f.write(build_feed(posts))
        # Update only the latest-posts list; preserve the rest of the home page.
        from home_latest_posts import sync
        home_path = os.path.join(ROOT, "index.html")
        with open(home_path, "rb") as f:
            home_before = f.read()
        home_after = sync(home_before.decode("utf-8"), posts).encode("utf-8")
        if home_after != home_before:
            with open(home_path, "wb") as f:
                f.write(home_after)
        # 著者欄・JSON-LD author を人物情報の正本（oishi-hiroyuki.org）へそろえる（冪等）
        n_author, author_errors = author_profile.apply_all(
            ROOT, extra_paths=[os.path.join(ROOT, "about", "author", "index.html")])
        for e in author_errors:
            print("  [著者欄] " + e)
        print("著者欄・JSON-LD 更新: %d ファイル" % n_author)
    print("記事 %d 件 / 品質ゲート未達 0 / 一覧: blog/index.html%s" % (len(posts), "（未書き込み:--check）" if args.check else ""))
    if not args.check:
        import tateuri_routes
        tateuri_routes.apply()
    return 0


if __name__ == "__main__":
    sys.exit(main())
