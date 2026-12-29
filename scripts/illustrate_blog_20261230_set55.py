"""Painterly raster covers/figures for the December 30 set-54 batch (morimachi).

Covers are generated painterly illustrations (no text) embedded as base64 WebP
in cover.svg, with cover.jpg as the binary. fig1.svg is a portrait composite:
a different crop of the painterly scene plus a data panel with the article's
key numbers. fig2.svg is a designed information diagram of the checking
method. Source rasters live in ../../images next to this working copy.
"""
import base64, io, json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT.parent / 'images'
SOURCES = {
 'chiseki': 'media-generation-warm-painterly-editorial-illus-0-64dab4a2-b950-41ac-b0d3-724249931b1a.webp',
 'amagata': 'media-generation-warm-painterly-editorial-illus-0-a1eb1d59-3a0c-462e-a287-666b0b83735a.webp',
 'toshokan': 'media-generation-warm-painterly-editorial-illus-0-e01b7bdc-26ca-44b9-8a42-3176115f33e9.webp',
 'bunka': 'media-generation-warm-painterly-editorial-illus-0-38ebac11-0084-4c38-af60-a0ed2759771c.webp',
}
CROP_X = {'chiseki': 250, 'amagata': 300, 'toshokan': 200, 'bunka': 150}
PANEL = {
 'chiseki': ('地籍調査2,372万円', ['三倉X・IX 合計0.31k㎡', '国・県が補助対象の75％', '1ha当たり約76.5万円']),
 'amagata': ('避難所備品480.7万円', ['防災倉庫等を設置', '飲料水・携帯ミニトイレ備蓄', '食料45,000食を年9,000食更新']),
 'toshokan': ('図書館運営2,474.4万円', ['指定管理・開館292日', '1日約8.5万円の規模', '蔵書点検は3月3日から6日']),
 'bunka': ('舞台照明更新4,994万円', ['修繕750万円と合わせて5,744万円', '管理委託3,593.9万円', '文化会館まわり約1億38万円']),
}
METHOD = {
 'chiseki': ['予算で対象地区と面積を確認', '2年度分で単価を比較', '議会で立会いの進め方を確認', '小字と時期の未確認を分ける'],
 'amagata': ['予算で備品費と財源を確認', '議会で倉庫と備蓄を確認', '食料更新の規模を換算', '品目と数量の未確認を分ける'],
 'toshokan': ['予算で運営費を確認', '会議録で移行理由を確認', '県資料で開館日数を確認', '内訳と期間の未確認を分ける'],
 'bunka': ['予算で更新と修繕を確認', '2年度分で工事の移りを確認', '議会で増加要因を確認', '工事期間の未確認を分ける'],
}
ACCENT = {'chiseki': '#3f7d6e', 'amagata': '#b5892f', 'toshokan': '#5b5ea6', 'bunka': '#8a3b4d'}

def b64_webp(im, quality=60):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality)
    return base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2026-12-30-set55.json').read_text(encoding='utf8'))
    sheet = Image.new('RGB', (900, 1600), 'white')
    for i, p in enumerate(posts):
        key = p['key']
        d = ROOT / 'blog' / p['slug']
        d.mkdir(parents=True, exist_ok=True)
        src = Image.open(IMG / SOURCES[key]).convert('RGB')
        # cover.jpg binary 1200x675
        cover = src.resize((1200, 675))
        cover.save(d / 'cover.jpg', quality=76, optimize=True)
        # cover.svg 1000x560 embedded raster
        cov = src.resize((1000, 563)).crop((0, 1, 1000, 561))
        title = esc(p['scene'])
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560" width="1000" height="560" '
               f'data-illustration="mori-editorial" role="img" aria-label="{title}。森町の地形と記事の資料を主題にした概念イラスト。">'
               f'<title>{title}</title><image href="data:image/webp;base64,{b64_webp(cov)}" x="0" y="0" width="1000" height="560" '
               f'preserveAspectRatio="xMidYMid slice"/></svg>')
        (d / 'cover.svg').write_text(svg, encoding='utf8')
        # fig1 portrait: scene crop + data panel
        x = CROP_X[key]
        crop = src.crop((x, 0, x + 1502, 1152)).resize((600, 460))
        head, lines = PANEL[key]
        rows = ''.join(
            f'<rect x="36" y="{560 + j * 72}" width="528" height="56" rx="14" fill="#ffffff" stroke="{ACCENT[key]}" stroke-width="3"/>'
            f'<text x="300" y="{596 + j * 72}" font-family="sans-serif" font-size="27" font-weight="bold" fill="#2c3550" text-anchor="middle">{esc(t)}</text>'
            for j, t in enumerate(lines))
        fig1 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 800" width="600" height="800" '
                f'data-illustration="mori-editorial" role="img" aria-label="{title}と、{esc(head)}の数字パネル。森町の地形と記事の資料を主題にした概念イラスト。">'
                f'<title>{title}</title>'
                f'<rect x="0" y="0" width="600" height="800" fill="#fdf6e3"/>'
                f'<image href="data:image/webp;base64,{b64_webp(crop)}" x="0" y="0" width="600" height="460" preserveAspectRatio="xMidYMid slice"/>'
                f'<rect x="0" y="460" width="600" height="340" fill="#fdf6e3"/>'
                f'<text x="300" y="522" font-family="sans-serif" font-size="34" font-weight="bold" fill="{ACCENT[key]}" text-anchor="middle">{esc(head)}</text>'
                f'{rows}</svg>')
        (d / 'fig1.svg').write_text(fig1, encoding='utf8')
        # fig2 portrait information diagram of the checking method
        steps = ''.join(
            f'<rect x="48" y="{190 + j * 138}" width="504" height="104" rx="18" fill="#ffffff" stroke="{ACCENT[key]}" stroke-width="3"/>'
            f'<circle cx="104" cy="{242 + j * 138}" r="30" fill="{ACCENT[key]}"/>'
            f'<text x="104" y="{254 + j * 138}" font-family="sans-serif" font-size="32" font-weight="bold" fill="#ffffff" text-anchor="middle">{j + 1}</text>'
            f'<text x="152" y="{254 + j * 138}" font-family="sans-serif" font-size="25" font-weight="bold" fill="#2c3550">{esc(t)}</text>'
            + (f'<path d="M104 {296 + j * 138} V{326 + j * 138}" stroke="{ACCENT[key]}" stroke-width="6"/>' if j < 3 else '')
            for j, t in enumerate(METHOD[key]))
        fig2 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 800" width="600" height="800" '
                f'data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{esc(p["method"])}</title>'
                f'<rect x="0" y="0" width="600" height="800" fill="#eef3ea"/>'
                f'<text x="300" y="96" font-family="sans-serif" font-size="36" font-weight="bold" fill="#2c3550" text-anchor="middle">調べた手順</text>'
                f'<text x="300" y="142" font-family="sans-serif" font-size="24" fill="#5a6478" text-anchor="middle">一次資料で数字を確かめる</text>'
                f'{steps}</svg>')
        (d / 'fig2.svg').write_text(fig2, encoding='utf8')
        sheet.paste(cover.resize((300, 169)), (600, i * 400 + 116))
        sheet.paste(crop.resize((300, 230)), (0, i * 400 + 85))
    out = ROOT / 'work-records/browser-proof/20261230-set55'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four painterly covers, fig1 scene+data panels, fig2 method diagrams')

if __name__ == '__main__':
    main()
