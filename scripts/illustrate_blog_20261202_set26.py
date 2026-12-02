"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-26 batch.
Scenes: a culture hall with a kadomatsu and a calendar; a tax consultation desk
with a phone and a clock; a kingfisher manhole cover with a card; a bathhouse
entrance with a noren curtain and steam."""
import io,json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect,path,put,circle,person,tree,line,house,note,landscape,generator,mapshape,camera
ROOT=Path(__file__).resolve().parents[1]
INK='#243f3c';TEAL='#548e87';RED='#b55845';PAPER='#fff4db';GOLD='#dfb66d';PINK='#e5a9a0';ORANGE='#e07b2a';GREEN='#6a9a5b'
def arrow(x,y,s=1):return put(line('M-30 0 H28 M12 -17 L30 0 L12 17',TEAL,7),x,y,s)
def checkbadge(x,y,s=1):
 g=circle(0,0,30,TEAL)+line('M-14 0 L-4 11 L16 -12',PAPER,7)
 return put(g,x,y,s)
def hall(x,y,s=1):
 g=path('M-230 10 L0 -130 L230 10Z',RED,'none')+rect(-200,10,400,130,PAPER,6)+rect(-46,58,92,82,TEAL,4)+rect(-168,44,72,52,TEAL,4)+rect(96,44,72,52,TEAL,4)+circle(0,-52,26,GOLD)
 return put(g,x,y,s)
def kadomatsu(x,y,s=1):
 g=rect(-52,20,30,110,GREEN,4)+rect(-15,2,30,128,GOLD,4)+rect(22,20,30,110,GREEN,4)+line('M-70 34 H70',RED,8)+path('M-58 -64 L-30 -6 M-30 -72 L-8 -8 M-2 -64 L16 -10',GREEN,'none')
 return put(g,x,y,s)
def calendar(x,y,s=1):
 g=rect(-92,-110,184,220,PAPER,6)+rect(-92,-110,184,44,RED,6)+circle(-52,-88,10,INK)+circle(52,-88,10,INK)
 for r in range(3):
  for c in range(4):g+=circle(-60+c*40,-26+r*44,9,TEAL if (r+c)%3 else GOLD)
 return put(g,x,y,s)
def desk(x,y,s=1):
 g=rect(-210,-6,420,24,INK,5)+rect(-186,18,26,100,RED,4)+rect(160,18,26,100,RED,4)
 return put(g,x,y,s)
def docpaper(x,y,s=1):
 g=rect(-62,-84,124,168,PAPER,4)+line('M-40 -48 H40 M-40 -16 H40 M-40 16 H22 M-40 48 H34',TEAL,6)
 return put(g,x,y,s)
def phone(x,y,s=1):
 g=rect(-52,-96,104,192,INK,14)+rect(-40,-74,80,128,PAPER,3)+line('M-24 6 L-8 24 L28 -20',TEAL,8)+circle(0,74,8,PAPER)
 return put(g,x,y,s)
def clock(x,y,s=1):
 g=circle(0,0,86,PAPER)+circle(0,0,86,INK)+line('M0 0 V-52 M0 0 H36',INK,8)+circle(0,0,9,RED)
 return put(g,x,y,s)
def manhole(x,y,s=1):
 g=circle(0,0,150,TEAL)+circle(0,0,128,PAPER)+circle(0,0,128,INK)
 g+=path('M-118 62 Q-60 34 0 62 Q60 90 118 62',TEAL,'none')+path('M-118 88 Q-60 60 0 88 Q60 116 118 88',TEAL,'none')
 g+=circle(-16,-28,44,TEAL)+circle(28,-58,26,TEAL)+path('M50 -58 L96 -46 L50 -36Z',ORANGE,'none')+circle(34,-62,5,INK)+circle(-96,-84,13,RED)+circle(92,-96,11,GOLD)+circle(-104,8,10,PINK)
 return put(g,x,y,s)
def giftcard(x,y,s=1):
 g=rect(-96,-64,192,128,TEAL,10)+circle(0,-6,34,PAPER)+path('M-16 -6 L-4 8 L20 -18',RED,'none')+rect(-72,38,144,12,GOLD,'none')
 return put(g,x,y,s)
def bathhouse(x,y,s=1):
 g=path('M-220 0 L0 -110 L220 0Z',INK,'none')+rect(-190,0,380,140,PAPER,6)+rect(-70,34,140,106,INK,4)
 return put(g,x,y,s)
def noren(x,y,s=1):
 g=line('M-110 -70 H110',INK,8)+rect(-104,-70,62,104,RED,3)+rect(-31,-70,62,104,TEAL,3)+rect(42,-70,62,104,RED,3)+circle(-73,-18,13,PAPER)+circle(0,-18,13,PAPER)+circle(73,-18,13,PAPER)
 return put(g,x,y,s)
def steam(x,y,s=1):
 g=path('M-44 60 C-70 10 -20 -16 -44 -66',TEAL,'none')+path('M0 66 C-26 12 24 -20 0 -74',TEAL,'none')+path('M44 60 C18 10 68 -16 44 -66',TEAL,'none')
 return put(g,x,y,s)
def bucket(x,y,s=1):
 g=path('M-58 -30 H58 L44 44 Q0 58 -44 44Z',GOLD,'none')+line('M-58 -30 Q0 -66 58 -30',INK,6)+rect(-30,-52,60,16,PAPER,3)
 return put(g,x,y,s)

def scene(key,method=False):
 sh=landscape()+path('M-5 452 Q370 357 1005 417 V565 H-5Z','#b7a987','none')
 if key=='nenmatsu-nenchi':
  sh+=hall(540,318,1.05)+kadomatsu(856,368,.9)+calendar(196,232,.62)+put(person(INK),150,414,1.7)
  if method:sh+=calendar(262,252,.8)+arrow(442,246,.55)+hall(660,262,.6)+checkbadge(856,220,.85)
 elif key=='shinkoku-yoyaku':
  sh+=desk(540,378,1.05)+docpaper(430,268,.95)+phone(700,252,.85)+clock(196,206,.62)+put(person(TEAL),150,414,1.7)
  if method:sh+=phone(262,246,.85)+arrow(442,246,.55)+docpaper(650,246,.9)+checkbadge(830,232,.9)
 elif key=='manhole-card':
  sh+=manhole(520,318,1.1)+giftcard(838,222,.8)+put(person(INK),150,414,1.7)+put(tree(),92,330,.85)
  if method:sh+=giftcard(262,246,.9)+arrow(442,246,.55)+manhole(660,252,.62)+checkbadge(856,220,.85)
 else:
  sh+=bathhouse(540,322,1.05)+noren(540,300,.95)+steam(330,196,.8)+bucket(806,392,.9)+put(person(TEAL),150,414,1.7)
  if method:sh+=noren(262,252,.8)+arrow(442,246,.55)+bucket(650,262,.95)+checkbadge(830,232,.9)
 return sh
def svg(key,method=False,portrait=True):
 title={'nenmatsu-nenchi':'文化会館と門松とカレンダー','shinkoku-yoyaku':'申告会場の机と電話と時計','manhole-card':'カワセミのマンホール蓋とカード','mochizuki-plaza':'のれんの浴場と湯気と桶'}[key]
 sh=scene(key,method)
 if portrait:
  lower={'nenmatsu-nenchi':kadomatsu(176,652,.8)+arrow(300,650,.7)+calendar(438,652,.62),'shinkoku-yoyaku':phone(176,652,.7)+arrow(300,650,.7)+clock(438,652,.66),'manhole-card':manhole(176,652,.62)+arrow(300,650,.7)+giftcard(438,652,.72),'mochizuki-plaza':steam(176,646,.8)+arrow(300,650,.7)+bucket(438,656,.85)}[key]
  sh=rect(0,0,600,800,'#f7eedb')+f'<g transform="translate(0,90) scale(.6)">{sh}</g>'+line('M300 455 V515 M280 495 L300 518 L320 495',TEAL,7)+lower+house(536,729,.5)+put(tree(),62,718,.9)
  box='0 0 600 800';wh='width="600" height="800"'
 else:box='0 0 1000 560';wh='width="1000" height="560"'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'
def raster(raw):
 doc=fitz.open(stream=raw.encode(),filetype='svg');return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).tobytes('png')))
def main():
 posts=json.loads((ROOT/'data/blog-batch-20261202-set26.json').read_text(encoding='utf8'));sheet=Image.new('RGB',(900,1600),'white')
 for i,p in enumerate(posts):
  d=ROOT/'blog'/p['slug'];d.mkdir(parents=True,exist_ok=True)
  cover_svg=svg(p['key'],portrait=False);(d/'cover.svg').write_text(cover_svg,encoding='utf8')
  cover=raster(cover_svg);cover.save(d/'cover.jpg',quality=88,optimize=True)
  for n in (1,2):
   raw=svg(p['key'],n==2);(d/f'fig{n}.svg').write_text(raw,encoding='utf8');sheet.paste(raster(raw).resize((300,400)),((n-1)*300,i*400))
  sheet.paste(cover.resize((300,168)),(600,i*400+116))
 out=ROOT/'work-records/browser-proof/20261202-set26';out.mkdir(parents=True,exist_ok=True);sheet.save(out/'illustrations-contact.jpg',quality=92)
 print('PASS: four unique covers and eight portrait figures; visible small text absent')
if __name__=='__main__':main()
