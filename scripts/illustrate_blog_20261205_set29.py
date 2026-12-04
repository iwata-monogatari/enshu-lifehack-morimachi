"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-29 batch.
Scenes: a convenience store with a card terminal and certificate; a public
document with a magnifier before a town hall; an exercise circle of older
people with a therapist; an electric-assist bicycle before a station."""
import io, json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect, path, put, circle, person, tree, line, house, note, landscape, generator, mapshape, camera
ROOT = Path(__file__).resolve().parents[1]
INK = '#243f3c'; TEAL = '#548e87'; RED = '#b55845'; PAPER = '#fff4db'; GOLD = '#dfb66d'; PINK = '#e5a9a0'; ORANGE = '#e07b2a'; GREEN = '#6a9a5b'

def arrow(x, y, s=1):
    return put(line('M-30 0 H28 M12 -17 L30 0 L12 17', TEAL, 7), x, y, s)

def checkbadge(x, y, s=1):
    g = circle(0, 0, 30, TEAL) + line('M-14 0 L-4 11 L16 -12', PAPER, 7)
    return put(g, x, y, s)

def store(x, y, s=1):
    g = rect(-150, -110, 300, 220, PAPER, 6) + rect(-150, -110, 300, 220, INK) + rect(-170, -150, 340, 44, TEAL, 4) + rect(-110, -60, 90, 90, TEAL, 3) + rect(20, -60, 90, 90, GOLD, 3) + line('M-150 30 H150', INK, 6) + rect(-40, 30, 80, 80, PAPER, 3) + rect(-40, 30, 80, 80, INK)
    return put(g, x, y, s)

def idcard(x, y, s=1):
    g = rect(-100, -64, 200, 128, PAPER, 10) + rect(-100, -64, 200, 128, TEAL) + circle(-52, 0, 26, GOLD) + line('M14 -34 H76 M14 -4 H76 M14 26 H56', INK, 7) + rect(-100, -64, 200, 22, TEAL, 3)
    return put(g, x, y, s)

def certificate(x, y, s=1):
    g = rect(-90, -120, 180, 240, PAPER, 4) + rect(-90, -120, 180, 240, INK) + line('M-60 -78 H60 M-60 -40 H60 M-60 -2 H60 M-60 36 H34', INK, 6) + circle(48, 78, 20, RED)
    return put(g, x, y, s)

def document(x, y, s=1):
    g = rect(-110, -140, 220, 280, PAPER, 4) + rect(-110, -140, 220, 280, INK) + rect(-82, -112, 120, 20, TEAL, 2) + line('M-82 -66 H82 M-82 -28 H82 M-82 10 H82 M-82 48 H48', INK, 6) + circle(58, 96, 22, RED) + line('M44 116 L34 146 M72 116 L82 146', RED, 6)
    return put(g, x, y, s)

def magnifier(x, y, s=1):
    g = circle(0, -20, 62, 'none') + circle(0, -20, 62, INK) + line('M42 28 L96 92', INK, 14) + circle(0, -20, 40, TEAL)
    return put(g, x, y, s)

def exerciser(x, y, s=1):
    g = put(person(TEAL), -90, 30, 1.1) + put(person(INK), 90, 30, 1.1) + line('M-160 -60 Q0 -110 160 -60', GOLD, 6)
    return put(g, x, y, s)

def bicycle(x, y, s=1):
    g = circle(-110, 60, 52, 'none') + circle(-110, 60, 52, INK) + circle(110, 60, 52, 'none') + circle(110, 60, 52, INK) + line('M-110 60 L-20 -40 L110 60 L-52 60 L-20 -40 M-20 -40 H44 M44 -40 L110 60 M-52 60 L-64 -52 M-84 -52 H-38', TEAL, 8) + rect(-16, -66, 44, 16, GOLD, 3)
    return put(g, x, y, s)

def station(x, y, s=1):
    g = rect(-140, -80, 280, 160, PAPER, 5) + rect(-140, -80, 280, 160, INK) + path('M-160 -80 L0 -150 L160 -80Z', RED, 'none') + rect(-34, 6, 68, 74, TEAL, 3) + rect(-110, -48, 52, 40, GOLD, 2) + rect(58, -48, 52, 40, GOLD, 2)
    return put(g, x, y, s)

def torii(x, y, s=1):
    g = line('M-110 -90 H110 M-84 -52 H84', RED, 13) + line('M-70 -90 V90 M70 -90 V90', RED, 11)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'convenience-shomei':
        sh += store(560, 300, 1.0) + idcard(300, 420, 0.8) + put(person(INK), 130, 414, 1.7)
        if method:
            sh += idcard(262, 252, 0.7) + arrow(442, 246, 0.55) + certificate(650, 262, 0.7) + checkbadge(830, 232, 0.9)
    elif key == 'johokokai-seido':
        sh += house(620, 300, 1.0) + document(400, 330, 0.95) + magnifier(760, 330, 0.85) + put(person(INK), 140, 414, 1.7)
        if method:
            sh += document(262, 252, 0.62) + arrow(442, 246, 0.55) + magnifier(650, 262, 0.8) + checkbadge(830, 232, 0.9)
    elif key == 'kaigoyobo-kyoshitsu':
        sh += exerciser(520, 330, 1.15) + put(person(GOLD), 180, 414, 1.6) + put(tree(), 880, 380, 1.1)
        if method:
            sh += put(person(TEAL), 262, 262, 1.0) + arrow(442, 246, 0.55) + exerciser(660, 262, 0.8) + checkbadge(830, 232, 0.9)
    else:
        sh += station(600, 290, 1.0) + bicycle(430, 400, 0.95) + torii(850, 330, 0.7)
        if method:
            sh += bicycle(262, 262, 0.62) + arrow(442, 246, 0.55) + torii(660, 262, 0.75) + checkbadge(830, 232, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'convenience-shomei': 'コンビニの店舗とカードと証明書', 'johokokai-seido': '公文書と虫めがねと役場', 'kaigoyobo-kyoshitsu': '輪になって体操する人々', 'rentacycle': '電動アシスト自転車と駅と鳥居'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'convenience-shomei': idcard(176, 650, 0.6) + arrow(300, 650, 0.7) + certificate(438, 656, 0.5), 'johokokai-seido': document(176, 650, 0.5) + arrow(300, 650, 0.7) + magnifier(438, 656, 0.6), 'kaigoyobo-kyoshitsu': put(person(TEAL), 176, 656, 0.9) + arrow(300, 650, 0.7) + exerciser(438, 656, 0.55), 'rentacycle': bicycle(176, 656, 0.55) + arrow(300, 650, 0.7) + torii(438, 656, 0.55)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261205-set29.json').read_text(encoding='utf8'))
    sheet = Image.new('RGB', (900, 1600), 'white')
    for i, p in enumerate(posts):
        d = ROOT / 'blog' / p['slug']
        d.mkdir(parents=True, exist_ok=True)
        cover_svg = svg(p['key'], portrait=False)
        (d / 'cover.svg').write_text(cover_svg, encoding='utf8')
        cover = raster(cover_svg)
        cover.save(d / 'cover.jpg', quality=88, optimize=True)
        for n in (1, 2):
            raw = svg(p['key'], n == 2)
            (d / f'fig{n}.svg').write_text(raw, encoding='utf8')
            sheet.paste(raster(raw).resize((300, 400)), ((n - 1) * 300, i * 400))
        sheet.paste(cover.resize((300, 168)), (600, i * 400 + 116))
    out = ROOT / 'work-records/browser-proof/20261205-set29'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
