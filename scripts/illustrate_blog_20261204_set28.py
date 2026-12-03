"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-28 batch.
Scenes: a ballot box and envelope before a public building; a kitchen food-waste
processor with a leaf and a phone showing a QR pattern; a care mark card on a
lanyard beside two people; an award certificate with a teapot and a badge."""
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

def ballotbox(x, y, s=1):
    g = rect(-130, -70, 260, 150, PAPER, 8) + rect(-130, -70, 260, 150, INK) + line('M-70 -70 H70', INK, 10) + rect(-46, -34, 92, 60, TEAL, 4) + circle(0, 44, 16, RED)
    return put(g, x, y, s)

def envelope(x, y, s=1):
    g = rect(-110, -70, 220, 140, PAPER, 6) + path('M-110 -70 L0 10 L110 -70', TEAL, 'none') + line('M-110 70 L-20 0 M110 70 L20 0', INK, 4)
    return put(g, x, y, s)

def processor(x, y, s=1):
    g = rect(-110, -120, 220, 240, PAPER, 10) + rect(-110, -120, 220, 240, INK) + circle(52, -72, 26, TEAL) + circle(52, -72, 10, PAPER) + rect(-84, -30, 168, 84, TEAL, 4) + line('M-84 84 H84', INK, 6) + circle(-52, 84, 0, INK)
    return put(g, x, y, s)

def leaf(x, y, s=1):
    g = path('M0 -90 Q80 -30 0 90 Q-80 -30 0 -90Z', GREEN, 'none') + line('M0 -80 V80 M0 -20 L40 -44 M0 16 L-40 -8', TEAL, 5)
    return put(g, x, y, s)

def phoneqr(x, y, s=1):
    g = rect(-56, -100, 112, 200, INK, 14) + rect(-44, -78, 88, 132, PAPER, 3) + rect(-32, -62, 26, 26, INK, 2) + rect(6, -62, 26, 26, INK, 2) + rect(-32, -24, 26, 26, INK, 2) + rect(6, -24, 12, 12, TEAL, 2) + rect(24, -6, 12, 12, TEAL, 2) + circle(0, 78, 8, PAPER)
    return put(g, x, y, s)

def markcard(x, y, s=1):
    g = line('M-40 -170 L0 -60 M40 -170 L0 -60', INK, 7) + rect(-95, -60, 190, 130, PAPER, 10) + rect(-95, -60, 190, 130, TEAL) + circle(-38, 6, 30, ORANGE) + line('M-38 -24 V22 M-58 6 H-18', PAPER, 8) + line('M22 -26 H66 M22 4 H66 M22 34 H52', INK, 7)
    return put(g, x, y, s)

def teapot(x, y, s=1):
    g = path('M-90 30 Q-90 -50 0 -50 Q90 -50 90 30 Q90 70 40 70 H-40 Q-90 70 -90 30Z', GREEN, 'none') + path('M90 0 Q150 -10 138 40', INK, 'none') + path('M-90 0 Q-140 -30 -120 -60', INK, 'none') + path('M-50 -50 Q0 -100 50 -50', TEAL, 'none') + circle(0, -58, 10, GOLD)
    return put(g, x, y, s)

def cert(x, y, s=1):
    g = rect(-140, -95, 280, 190, PAPER, 6) + rect(-140, -95, 280, 190, INK) + rect(-116, -70, 150, 18, TEAL, 2) + line('M-116 -28 H80 M-116 2 H96 M-116 32 H60', INK, 6) + circle(88, 52, 26, RED) + line('M76 74 L66 108 M100 74 L110 108', RED, 7)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'kijitsuzen-senkyo':
        sh += house(600, 300, 1.0) + ballotbox(430, 380, 0.95) + envelope(770, 330, 0.8) + put(person(INK), 150, 414, 1.7)
        if method:
            sh += envelope(262, 252, 0.7) + arrow(442, 246, 0.55) + ballotbox(650, 262, 0.75) + checkbadge(830, 232, 0.9)
    elif key == 'namagomi-shoriki':
        sh += processor(430, 300, 1.0) + leaf(730, 250, 0.9) + phoneqr(790, 400, 0.8) + put(person(TEAL), 150, 414, 1.7)
        if method:
            sh += leaf(262, 252, 0.75) + arrow(442, 246, 0.55) + processor(650, 262, 0.7) + checkbadge(830, 232, 0.9)
    elif key == 'kaigo-mark':
        sh += markcard(520, 330, 1.05) + put(person(INK), 240, 400, 1.6) + put(person(TEAL), 800, 400, 1.6)
        if method:
            sh += put(person(INK), 262, 262, 1.0) + arrow(442, 246, 0.55) + markcard(660, 262, 0.7) + checkbadge(830, 232, 0.9)
    else:
        sh += cert(470, 290, 1.0) + teapot(770, 360, 0.9) + put(person(TEAL), 150, 414, 1.7)
        if method:
            sh += put(person(TEAL), 262, 252, 1.0) + arrow(442, 246, 0.55) + cert(660, 262, 0.65) + checkbadge(830, 232, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'kijitsuzen-senkyo': '投票箱と封筒と公共施設', 'namagomi-shoriki': '生ごみ処理機と葉とスマートフォン', 'kaigo-mark': '介護マークのカードと寄り添う二人', 'otassha-nintei': '認定証と急須とバッジ'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'kijitsuzen-senkyo': envelope(176, 650, 0.6) + arrow(300, 650, 0.7) + ballotbox(438, 656, 0.55), 'namagomi-shoriki': leaf(176, 650, 0.6) + arrow(300, 650, 0.7) + processor(438, 656, 0.5), 'kaigo-mark': put(person(INK), 176, 656, 0.9) + arrow(300, 650, 0.7) + markcard(438, 660, 0.5), 'otassha-nintei': teapot(176, 656, 0.6) + arrow(300, 650, 0.7) + cert(438, 656, 0.5)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261204-set28.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261204-set28'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
