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
 'rsv': 'media-generation-warm-painterly-editorial-illus-0-d3d24d27-4625-474b-9931-892783063d95.webp',
 'iju': 'media-generation-warm-painterly-editorial-illus-0-2f118f0b-afdf-46fb-be39-bc66359fc634.webp',
 'taihu': 'media-generation-warm-painterly-editorial-illus-0-d38c5163-ebce-4ea7-9243-e678f394ee4a.webp',
 'rindo': 'media-generation-warm-painterly-editorial-illus-0-24b4782e-171d-431e-938f-9778f6817ebe.webp',
}
CROP_X = {'rsv': 250, 'iju': 300, 'taihu': 200, 'rindo': 150}
PANEL = {
 'rsv': ('定期接種180万円', ['対象は妊娠28週0日から36週6日', '受けられる期間は63日間', '委託料165万円・負担金15万円']),
 'iju': ('移住就業支援120万円', ['世帯100万円・単身60万円', '子1人で100万円加算', '予算は世帯1件と残り20万円']),
 'taihu': ('耐風改修上限55.2万円', ['診断の上限は2.1万円', '負担割合は合計23パーセント', '工事費240万円で上限に届く']),
 'rindo': ('林道3事業2,888.5万円', ['橋梁点検診断1,038.2万円', '明ヶ島線整備924万円', '町単独の維持926.3万円']),
}
METHOD = {
 'rsv': ['予算で事業費と内訳を確認', '議会で定期接種の開始を確認', '国の案内で対象週数を換算', '費用と場所の未確認を分ける'],
 'iju': ['予算で事業費と財源を確認', '2年度分で枠の規模を比較', '国の支援額で件数を換算', '期限と求人の未確認を分ける'],
 'taihu': ['広報で上限と対象を確認', '計画で負担割合を確認', '予算枠を前年度と比較', '受付期間の未確認を分ける'],
 'rindo': ['予算で林道3事業を確認', '前年度の災害復旧と比較', '議会で整備の位置付けを確認', '対象橋と区間の未確認を分ける'],
}
ACCENT = {'rsv': '#b5892f', 'iju': '#3f7d6e', 'taihu': '#8a3b4d', 'rindo': '#2e5e4e'}

def b64_webp(im, quality=60):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality)
    return base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2026-12-31-set56.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261231-set56'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four painterly covers, fig1 scene+data panels, fig2 method diagrams')

if __name__ == '__main__':
    main()
