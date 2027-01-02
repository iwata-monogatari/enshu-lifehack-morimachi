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
 'tokiwa': 'media-generation-warm-painterly-editorial-illus-0-b026a9ae-9635-4e2c-91a5-0a09a094136d.webp',
 'tokubetsu': 'media-generation-warm-painterly-editorial-illus-0-cbdcfb91-b066-487e-b99e-83fec8efc245.webp',
 'juenchi': 'media-generation-warm-painterly-editorial-illus-0-7df0fb9a-a563-4529-a720-f0568cd48e05.webp',
 'shinrin': 'media-generation-warm-painterly-editorial-illus-0-96f745da-c864-4d59-bc84-d576eec7b62e.webp',
}
CROP_X = {'tokiwa': 250, 'tokubetsu': 300, 'juenchi': 200, 'shinrin': 150}
PANEL = {
 'tokiwa': ('ときわこども園給付1億3,831万円', ['保育分13,269.8万円・教育分561.2万円', '定員110人で1人当たり約120.6万円', '幼稚園部は園へ直接問い合わせ']),
 'tokubetsu': ('特別支援教育732.4万円', ['支援695万円・通級37.4万円', '支援員15人と通級支援員5人', '配置は前年のとおりと答弁']),
 'juenchi': ('樹園地再編978万円', ['向天方800万円・中川178万円', '前年度680万円から約43.8パーセント増', '農家への補助金ではなく負担金']),
 'shinrin': ('森林整備1,500万円', ['意向調査の結果に基づく間伐等', '譲与税充当4事業の約67.9パーセント', '前年度から約13.6パーセント増']),
}
METHOD = {
 'tokiwa': ['予算で給付額と財源を確認', '議会で移行の説明を確認', '入所案内で定員と入口を確認', '切り替え手続きの未確認を分ける'],
 'tokubetsu': ['予算で内訳と財源を確認', '議会で配置人数を確認', '前年度と計上額を比較', '対象と手続きの未確認を分ける'],
 'juenchi': ['予算で2地区の負担金を確認', '前年度と増減を比較', '議会で計上の説明を確認', '工事時期の未確認を分ける'],
 'shinrin': ['予算で充当事業を確認', '交付額の推移と比較', '議会で事業の束を確認', '対象地区の未確認を分ける'],
}
ACCENT = {'tokiwa': '#3f7d6e', 'tokubetsu': '#b5892f', 'juenchi': '#c05a2e', 'shinrin': '#2e6b3e'}

def b64_webp(im, quality=60):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality)
    return base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2027-01-02-set58.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20270102-set58'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four painterly covers, fig1 scene+data panels, fig2 method diagrams')

if __name__ == '__main__':
    main()
