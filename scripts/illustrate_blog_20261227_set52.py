"""Painterly raster covers/figures for the December 27 set-52 batch (morimachi).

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
 'kouki': 'media-generation-warm-painterly-editorial-illus-0-40483ce8-b2a7-42a7-a97a-54fa44a7418c.webp',
 'hoiku': 'media-generation-warm-painterly-editorial-illus-0-f49e8e3e-2e8b-47e4-b825-d28b419c697d.webp',
 'shobo': 'media-generation-warm-painterly-editorial-illus-0-11859172-5e8a-4dff-9e5e-eb36574bb1a3.webp',
 'kuruma': 'media-generation-warm-painterly-editorial-illus-0-7039f881-0b64-4615-a57e-e81d8cc3a889.webp',
}
CROP_X = {'kouki': 250, 'hoiku': 200, 'shobo': 100, 'kuruma': 150}
PANEL = {
 'kouki': ('後期高齢者医療保険料', ['均等割52,500円・所得割9.60％', '対象額100万円で年148,500円', '前年度比6,600円増']),
 'hoiku': ('第2子以降の保育料', ['森町は令和6年4月から無料', '予算1,233万円・全額一般財源', '国は2027年9月から・年収470万円未満']),
 'shobo': ('消防関係 合計4億2,913.3万円', ['分担金3億6,396.1万円・一般会計3.48％', '1世帯あたり年約5.4万円', '常備84.8％・消防団等15.2％']),
 'kuruma': ('環境性能割は廃止済み', ['200万円の車で最大6万円差', '森町の交付金1,499.9万円減', '軽自動車の廃車は3月31日まで']),
}
METHOD = {
 'kouki': ['広域連合で料率を確認', '厚生労働省で全国平均を確認', '対象額ごとに年額を計算', '森町の分担金と窓口を確認'],
 'hoiku': ['広報で令和6年4月開始を確認', '予算概要で1,233万円を確認', '国の合意報道の条件を確認', '上限額で半額分を試算'],
 'shobo': ['予算概要で分担金を確認', '非常備消防費を合算', '人口・世帯数で割り算', '組合決算と並べて確認'],
 'kuruma': ['県公報で廃止日を確認', '総務省で旧税率を確認', '取得価額ごとに差を計算', '交付金と課税日を確認'],
}
ACCENT = {'kouki': '#7a6a9c', 'hoiku': '#c46a3a', 'shobo': '#b5452f', 'kuruma': '#3f6d8e'}

def b64_webp(im, quality=60):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality)
    return base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2026-12-27-set52.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261227-set52'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four painterly covers, fig1 scene+data panels, fig2 method diagrams')

if __name__ == '__main__':
    main()
