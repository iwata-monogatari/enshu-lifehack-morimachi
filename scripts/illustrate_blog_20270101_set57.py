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
 'nichiiki': 'media-generation-warm-painterly-editorial-illus-0-5888fc94-a3ed-4be7-9d9f-37fd735eb303.webp',
 'tabunka': 'media-generation-warm-painterly-editorial-illus-0-ae71ab86-e12b-4c24-b2d1-2cb8e6271106.webp',
 'kigyonin': 'media-generation-warm-painterly-editorial-illus-0-1b0ea256-593a-4129-9636-2f476779d858.webp',
 'giga': 'media-generation-warm-painterly-editorial-illus-0-bafb7f45-8a62-4f8f-a700-f7d947679bb1.webp',
}
CROP_X = {'nichiiki': 250, 'tabunka': 300, 'kigyonin': 200, 'giga': 150}
PANEL = {
 'nichiiki': ('二地域居住3事業1,358.5万円', ['モデル事業385万円・先導550万円', 'コーディネーター423.5万円', '支援金ではなく体制への予算']),
 'tabunka': ('多文化共生660.5万円', ['日本語教室と交流サロン', '翻訳機器2台は町内会へ貸出', '企業への学習支援補助']),
 'kigyonin': ('地域活性化起業人621.6万円', ['空き家の流通促進と人材育成', '所有者向け補助は200万円', '相談委託118.8万円と役割分担']),
 'giga': ('GIGA第2期1,236.7万円', ['端末使用料734万円が約6割', 'ネットワーク整備249.7万円', '令和7年度から約67.3パーセント減']),
}
METHOD = {
 'nichiiki': ['予算で3事業と配分を確認', '議会で体制整備の説明を確認', '町長のお知らせで着手を確認', '受入条件の未確認を分ける'],
 'tabunka': ['予算で事業費と財源を確認', '議会で機器と補助を確認', '町長のお知らせで新規を確認', '補助率の未確認を分ける'],
 'kigyonin': ['予算で人材と補助を比較', '議会で流通促進を確認', '空家等対策計画で方針を確認', '相談入口の未確認を分ける'],
 'giga': ['予算で内訳と割合を確認', '前年度と増減を比較', '町長のお知らせで更新を確認', '家庭負担の未確認を分ける'],
}
ACCENT = {'nichiiki': '#3f7d6e', 'tabunka': '#b5892f', 'kigyonin': '#8a3b4d', 'giga': '#2e5e8a'}

def b64_webp(im, quality=60):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality)
    return base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2027-01-01-set57.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20270101-set57'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four painterly covers, fig1 scene+data panels, fig2 method diagrams')

if __name__ == '__main__':
    main()
