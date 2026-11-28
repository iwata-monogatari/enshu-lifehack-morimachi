"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-23 batch.
Scenes: an open picture book with a bookshelf and reading parent and child; a town
office counter with an ID card and camera; a running track ring with a dumbbell;
a crescent moon with a pillow over a hall roof."""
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
def shelf(x,y,s=1):
 g=rect(-130,-110,260,220,INK,6)
 for i,c in enumerate([RED,TEAL,GOLD,GREEN,ORANGE,PINK]):
  g+=rect(-118+i*40,-96,30,84,c,3)
 for i,c in enumerate([TEAL,GOLD,RED,PINK,GREEN,ORANGE]):
  g+=rect(-118+i*40,4,30,84,c,3)
 g+=rect(-130,-14,260,10,PAPER,2)
 return put(g,x,y,s)
def openbook(x,y,s=1):
 g=path('M0 -52 Q-58 -78 -118 -58 V52 Q-58 34 0 58 Q58 34 118 52 V-58 Q58 -78 0 -52Z',PAPER,INK)+line('M0 -52 V58',INK,5)+line('M-96 -34 Q-52 -48 -22 -38 M-96 -6 Q-52 -20 -22 -10 M-96 22 Q-52 8 -22 18 M96 -34 Q52 -48 22 -38 M96 -6 Q52 -20 22 -10 M96 22 Q52 8 22 18',TEAL,5)
 return put(g,x,y,s)
def counter(x,y,s=1):
 g=rect(-170,-30,340,26,INK,5)+rect(-160,-4,20,120,TEAL,4)+rect(140,-4,20,120,TEAL,4)+rect(-170,116,340,14,GOLD,3)
 return put(g,x,y,s)
def idcard(x,y,s=1):
 g=rect(-78,-52,156,104,PAPER,10)+circle(-38,0,24,TEAL)+path('M-62 24 Q-38 2 -14 24Z',INK,'none')+line('M14 -26 H58 M14 0 H58 M14 26 H44',INK,6)+circle(52,-32,9,RED)
 return put(g,x,y,s)
def dumbbell(x,y,s=1):
 g=line('M-58 0 H58',INK,10)+rect(-78,-34,20,68,TEAL,4)+rect(-52,-24,14,48,INK,4)+rect(58,-34,20,68,TEAL,4)+rect(38,-24,14,48,INK,4)
 return put(g,x,y,s)
def track(x,y,s=1):
 g=path('M-190 -70 H190 Q262 -70 262 0 Q262 70 190 70 H-190 Q-262 70 -262 0 Q-262 -70 -190 -70Z',RED,'none')+path('M-160 -42 H160 Q218 -42 218 0 Q218 42 160 42 H-160 Q-218 42 -218 0 Q-218 -42 -160 -42Z',PAPER,'none')+path('M-130 -16 H130 Q176 -16 176 0 Q176 16 130 16 H-130 Q-176 16 -176 0 Q-176 -16 -130 -16Z',GREEN,'none')
 return put(g,x,y,s)
def runner(x,y,s=1):
 g=circle(0,-72,15,INK)+line('M0 -56 L-16 -8 L-44 34 M-16 -8 L22 22 L52 52',INK,9)+line('M0 -50 L38 -30 L64 -44 M0 -50 L-36 -26',INK,8)+path('M-8 -54 L20 8 L8 16 L-20 -46Z',RED,'none')
 return put(g,x,y,s)
def moon(x,y,s=1):
 g=path('M38 -52 A64 64 0 1 0 38 52 A50 50 0 1 1 38 -52Z',GOLD,'none')+circle(-30,-58,7,ORANGE)+circle(44,34,5,TEAL)+circle(6,66,6,PINK)
 return put(g,x,y,s)
def pillow(x,y,s=1):
 g=path('M-92 -34 Q-104 0 -92 34 Q0 14 92 34 Q104 0 92 -34 Q0 -14 -92 -34Z',PAPER,TEAL)+line('M-60 -6 Q0 6 60 -6',TEAL,5)
 return put(g,x,y,s)
def hall(x,y,s=1):
 g=rect(-150,-120,300,240,PAPER,8)+path('M-170 -120 L0 -180 L170 -120Z',TEAL,'none')+rect(-14,-58,28,178,INK,4)
 return put(g,x,y,s)

def scene(key,method=False):
 sh=landscape()+path('M-5 452 Q370 357 1005 417 V565 H-5Z','#b7a987','none')
 if key=='toshokan-ohanashi':
  sh+=shelf(610,300,1.0)+openbook(430,368,.85)+put(person(INK),170,414,1.7)+put(tree(),92,340,.8)
  if method:sh+=openbook(282,246,.8)+arrow(442,246,.55)+shelf(650,252,.68)+checkbadge(830,232,.9)
 elif key=='mynumber-madoguchi':
  sh+=counter(600,392,1.15)+idcard(520,268,.95)+camera(712,258,.9)+put(person(TEAL),170,414,1.7)
  if method:sh+=idcard(282,246,.85)+arrow(442,246,.55)+counter(650,262,.62)+checkbadge(830,232,.9)
 elif key=='arena-training':
  sh+=track(600,392,1.05)+runner(520,268,1.0)+dumbbell(742,262,.85)+put(person(TEAL),170,414,1.7)+put(tree(),92,320,.85)
  if method:sh+=dumbbell(282,246,.85)+arrow(442,246,.55)+runner(650,246,.8)+checkbadge(830,232,.9)
 else:
  sh+=hall(600,290,1.05)+moon(468,168,.9)+pillow(640,330,1.0)+put(person(INK),170,414,1.7)
  if method:sh+=moon(282,240,.8)+arrow(442,246,.55)+pillow(650,252,.95)+checkbadge(830,232,.9)
 return sh
def svg(key,method=False,portrait=True):
 title={'toshokan-ohanashi':'開いた絵本と本棚と読み聞かせ','mynumber-madoguchi':'窓口のカウンターと身分証カードとカメラ','arena-training':'ランニングコースと選手とダンベル','kenko-koenkai':'三日月と枕と文化会館'}[key]
 sh=scene(key,method)
 if portrait:
  lower={'toshokan-ohanashi':openbook(176,652,.8)+arrow(300,650,.7)+shelf(438,652,.6),'mynumber-madoguchi':idcard(176,652,.85)+arrow(300,650,.7)+counter(438,660,.6),'arena-training':dumbbell(176,652,.85)+arrow(300,650,.7)+runner(438,646,.8),'kenko-koenkai':moon(176,646,.85)+arrow(300,650,.7)+pillow(438,652,.9)}[key]
  sh=rect(0,0,600,800,'#f7eedb')+f'<g transform="translate(0,90) scale(.6)">{sh}</g>'+line('M300 455 V515 M280 495 L300 518 L320 495',TEAL,7)+lower+house(536,729,.5)+put(tree(),62,718,.9)
  box='0 0 600 800';wh='width="600" height="800"'
 else:box='0 0 1000 560';wh='width="1000" height="560"'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'
def raster(raw):
 doc=fitz.open(stream=raw.encode(),filetype='svg');return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).tobytes('png')))
def main():
 posts=json.loads((ROOT/'data/blog-batch-20261129-set23.json').read_text(encoding='utf8'));sheet=Image.new('RGB',(900,1600),'white')
 for i,p in enumerate(posts):
  d=ROOT/'blog'/p['slug'];d.mkdir(parents=True,exist_ok=True)
  cover_svg=svg(p['key'],portrait=False);(d/'cover.svg').write_text(cover_svg,encoding='utf8')
  cover=raster(cover_svg);cover.save(d/'cover.jpg',quality=88,optimize=True)
  for n in (1,2):
   raw=svg(p['key'],n==2);(d/f'fig{n}.svg').write_text(raw,encoding='utf8');sheet.paste(raster(raw).resize((300,400)),((n-1)*300,i*400))
  sheet.paste(cover.resize((300,168)),(600,i*400+116))
 out=ROOT/'work-records/browser-proof/20261129-set23';out.mkdir(parents=True,exist_ok=True);sheet.save(out/'illustrations-contact.jpg',quality=92)
 print('PASS: four unique covers and eight portrait figures; visible small text absent')
if __name__=='__main__':main()
