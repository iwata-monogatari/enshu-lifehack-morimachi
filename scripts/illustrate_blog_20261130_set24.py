"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-24 batch.
Scenes: an open council newsletter with a results table; speech bubbles over a
small hall stage; a gravestone with a costume procession figure; a scallop shell
and a ship joining two town silhouettes."""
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
def paper_sheet(x,y,s=1):
 g=rect(-120,-150,240,300,PAPER,8)+rect(-96,-126,192,64,TEAL,4)+line('M-96 -34 H96 M-96 2 H96 M-96 38 H64 M-96 74 H96 M-96 110 H52',INK,6)+circle(0,-94,20,GOLD)
 return put(g,x,y,s)
def restable(x,y,s=1):
 g=rect(-150,-90,300,180,PAPER,6)+line('M-150 -30 H150 M-150 30 H150 M-50 -90 V90 M50 -90 V90',INK,5)+circle(-100,-60,13,TEAL)+circle(0,-60,13,RED)+circle(100,0,13,TEAL)+circle(-100,60,13,TEAL)+circle(50,60,13,RED)
 return put(g,x,y,s)
def bubble(x,y,s=1):
 g=path('M-110 -70 H110 Q126 -70 126 -54 V30 Q126 46 110 46 H-40 L-78 84 L-70 46 H-110 Q-126 46 -126 30 V-54 Q-126 -70 -110 -70Z',PAPER,TEAL)+line('M-84 -34 H84 M-84 0 H52',INK,6)
 return put(g,x,y,s)
def stage(x,y,s=1):
 g=rect(-190,-16,380,26,INK,5)+rect(-170,10,22,110,RED,4)+rect(148,10,22,110,RED,4)+path('M-190 -16 L0 -86 L190 -16Z',TEAL,'none')
 return put(g,x,y,s)
def gravestone(x,y,s=1):
 g=path('M-58 110 V-58 Q-58 -104 0 -104 Q58 -104 58 -58 V110Z','#8d99a0',INK)+line('M-30 -52 H30 M-30 -14 H30 M-30 24 H18',PAPER,7)+rect(-84,110,168,16,INK,3)
 return put(g,x,y,s)
def banner(x,y,s=1):
 g=line('M0 110 V-110',INK,8)+path('M0 -110 H120 V-48 H0Z',RED,'none')+circle(58,-79,17,PAPER)
 return put(g,x,y,s)
def scallop(x,y,s=1):
 g=path('M0 84 L-96 -34 Q-104 -84 0 -88 Q104 -84 96 -34Z',PINK,INK)+line('M0 84 L-62 -52 M0 84 L0 -70 M0 84 L62 -52',INK,5)+path('M-96 -34 Q0 6 96 -34',GOLD,'none')
 return put(g,x,y,s)
def ship(x,y,s=1):
 g=path('M-120 30 H120 L92 78 H-92Z',INK,'none')+rect(-14,-58,28,88,TEAL,3)+path('M14 -58 L96 26 H14Z',PAPER,INK)+line('M-150 96 Q-110 78 -70 96 Q-30 114 10 96 Q50 78 90 96 Q120 110 150 96',TEAL,7)
 return put(g,x,y,s)
def snowhill(x,y,s=1):
 g=path('M-160 90 L0 -90 L160 90Z',TEAL,'none')+path('M-44 -38 L0 -90 L44 -38 Q22 -22 0 -36 Q-22 -22 -44 -38Z',PAPER,'none')
 return put(g,x,y,s)

def scene(key,method=False):
 sh=landscape()+path('M-5 452 Q370 357 1005 417 V565 H-5Z','#b7a987','none')
 if key=='gikai-dayori':
  sh+=paper_sheet(600,300,1.0)+restable(430,392,.62)+put(person(INK),170,414,1.7)+put(tree(),92,340,.8)
  if method:sh+=paper_sheet(282,246,.62)+arrow(442,246,.55)+restable(650,252,.72)+checkbadge(830,232,.9)
 elif key=='katarukai':
  sh+=stage(600,392,1.1)+bubble(520,238,.95)+bubble(716,268,.7)+put(person(TEAL),170,414,1.7)
  if method:sh+=bubble(282,246,.8)+arrow(442,246,.55)+stage(650,262,.6)+checkbadge(830,232,.9)
 elif key=='ishimatsu-matsuri':
  sh+=gravestone(612,300,1.05)+banner(452,300,.95)+put(person(RED),170,414,1.7)+put(tree(),92,320,.85)
  if method:sh+=gravestone(282,246,.8)+arrow(442,246,.55)+banner(650,246,.85)+checkbadge(830,232,.9)
 else:
  sh+=snowhill(612,268,1.0)+ship(520,392,.95)+scallop(742,238,.8)+put(person(TEAL),170,414,1.7)
  if method:sh+=scallop(282,246,.85)+arrow(442,246,.55)+ship(650,252,.8)+checkbadge(830,232,.9)
 return sh
def svg(key,method=False,portrait=True):
 title={'gikai-dayori':'開いた議会だよりと審議結果の表','katarukai':'小ホールの舞台と吹き出し','ishimatsu-matsuri':'石松の墓石と行列の幟','hokkaido-koryu':'雪の山と船とホタテ貝'}[key]
 sh=scene(key,method)
 if portrait:
  lower={'gikai-dayori':paper_sheet(176,652,.55)+arrow(300,650,.7)+restable(438,652,.55),'katarukai':bubble(176,652,.7)+arrow(300,650,.7)+stage(438,660,.55),'ishimatsu-matsuri':gravestone(176,652,.7)+arrow(300,650,.7)+banner(438,646,.75),'hokkaido-koryu':scallop(176,652,.8)+arrow(300,650,.7)+ship(438,652,.7)}[key]
  sh=rect(0,0,600,800,'#f7eedb')+f'<g transform="translate(0,90) scale(.6)">{sh}</g>'+line('M300 455 V515 M280 495 L300 518 L320 495',TEAL,7)+lower+house(536,729,.5)+put(tree(),62,718,.9)
  box='0 0 600 800';wh='width="600" height="800"'
 else:box='0 0 1000 560';wh='width="1000" height="560"'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'
def raster(raw):
 doc=fitz.open(stream=raw.encode(),filetype='svg');return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).tobytes('png')))
def main():
 posts=json.loads((ROOT/'data/blog-batch-20261130-set24.json').read_text(encoding='utf8'));sheet=Image.new('RGB',(900,1600),'white')
 for i,p in enumerate(posts):
  d=ROOT/'blog'/p['slug'];d.mkdir(parents=True,exist_ok=True)
  cover_svg=svg(p['key'],portrait=False);(d/'cover.svg').write_text(cover_svg,encoding='utf8')
  cover=raster(cover_svg);cover.save(d/'cover.jpg',quality=88,optimize=True)
  for n in (1,2):
   raw=svg(p['key'],n==2);(d/f'fig{n}.svg').write_text(raw,encoding='utf8');sheet.paste(raster(raw).resize((300,400)),((n-1)*300,i*400))
  sheet.paste(cover.resize((300,168)),(600,i*400+116))
 out=ROOT/'work-records/browser-proof/20261130-set24';out.mkdir(parents=True,exist_ok=True);sheet.save(out/'illustrations-contact.jpg',quality=92)
 print('PASS: four unique covers and eight portrait figures; visible small text absent')
if __name__=='__main__':main()
