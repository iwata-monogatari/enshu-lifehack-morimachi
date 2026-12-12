"""Source capture and assembly for the December 11 set-35 batch (morimachi).
Adapted from build_blog_20261210_set34.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261212-set36'
DATE='2026-12-12'
META=ROOT/'data/blog-batch-20261212-set36.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'suido-kaishi-a':['森町「水道の開始・廃止・名義変更等の届出について」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/jogesuido/1405.html'],
'suido-kaishi-b':['森町「上水道・簡易水道の検針・料金等について」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/jogesuidoka/josuidokanrigakari/1/1/667.html'],
'suido-kaishi-c':['森町「漏水のみつけ方と水道料金の減免について」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/jogesuido/1407.html'],
'okuyami-a':['森町「お悔やみ」','https://www.town.morimachi.shizuoka.jp/gyosei/lifeevent/okuyami/1830.html'],
'okuyami-b':['森町「お悔やみ」','https://www.town.morimachi.shizuoka.jp/gyosei/lifeevent/okuyami/index.html'],
'okuyami-c':['森町「国民健康保険」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/juminseikatsuka/kokuhonenkinkakari/2/1/528.html'],
'arena-dantai-a':['森町「森町の体育施設」','https://www.town.morimachi.shizuoka.jp/gyosei/kanko_bunka/sports/1161.html'],
'arena-dantai-b':['森町「森町公共施設予約システムの運用開始について」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/machinogaiyo/machinoshisetsu/7022.html'],
'arena-dantai-c':['森町「スポーツ」','https://www.town.morimachi.shizuoka.jp/gyosei/kanko_bunka/sports/index.html'],
'sakura-chushajo-a':['森町「太田川桜堤の駐車場について」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/chushajo_sharyo/1496.html'],
'sakura-chushajo-b':['森町「桜の開花状況について」','https://www.town.morimachi.shizuoka.jp/gyosei/kanko_bunka/kanko/5933.html'],
'sakura-chushajo-c':['森町「観光案内・地図」','https://www.town.morimachi.shizuoka.jp/gyosei/kanko_bunka/kanko/1691.html']}
def fetch_sources():
 OUT.mkdir(parents=True,exist_ok=True)
 def fetch(k):
  url=SOURCES[k][1]
  try:
   op=urllib.request.build_opener()
   with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:data=r.read();status=r.status;final=r.url
   (OUT/f'source-{k}.bin').write_bytes(data)
   s=BeautifulSoup(data,'html.parser')
   for e in s.select('script,style'):e.decompose()
   (OUT/f'source-{k}.txt').write_text(s.get_text(' ',strip=True),encoding='utf8')
   return dict(key=k,url=url,status=status,final_url=final,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),checked_at=datetime.datetime.now().isoformat())
  except Exception as e:return dict(key=k,url=url,status=0,error=str(e))
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:rows=list(ex.map(fetch,SOURCES))
 save(OUT/'sources-http.json',rows)
 print(json.dumps([dict(key=r['key'],status=r['status'],error=r.get('error','')) for r in rows],ensure_ascii=False))
 return all(r['status']==200 for r in rows)

def assemble():
 ledger=ROOT/'data/blog-posts.json';data=json.loads(ledger.read_text(encoding='utf8'))
 for p in POSTS:
  folder=ROOT/'blog'/p['slug'];folder.mkdir(exist_ok=True)
  p['sources']=p['source_keys'];page(p,folder,SOURCES,date=DATE)
  f=folder/'index.html';raw=f.read_text(encoding='utf8')
  raw=re.sub(r'(src="/blog/[^\"]+/fig[12]\.svg") width="1000" height="560"',r'\1 width="600" height="800"',raw)
  raw=raw.replace('公開状況や案内は変わる場合があります。現地を訪れる前に管理者の最新案内をご確認ください。','サービスや手続きの案内は変わる場合があります。利用・申請前に公式の最新案内をご確認ください。')
  raw=raw.replace('/blog/'+p['slug']+'/cover.jpg','/blog/'+p['slug']+'/cover.svg')
  f.write_text(raw,encoding='utf8')
  rev=ROOT/'blog'/p['reverse']/'index.html';old=rev.read_text(encoding='utf8');href='/blog/'+p['slug']+'/'
  if href not in old:
   start=old.index('<div class="post-editorial-body">');paras=list(re.finditer(r'<p(?:\s[^>]*)?>.*?</p>',old[start:],re.S));pos=start+paras[4].end()
   old=old[:pos]+f'<p>{p["lead"]}<a href="{href}">{p["title"]}</a>で確認できます。</p>'+old[pos:]
   old=re.sub(r'("dateModified"\s*:\s*")[^\"]+',r'\g<1>'+DATE,old)
   old=old.replace('/assets/blog.css','/assets/site.css')
   rev.write_text(old,encoding='utf8')
  next(r for r in data['posts'] if r['slug']==p['reverse'])['modified']=DATE
  row={k:p[k] for k in ['slug','title','query','description']}
  row.update(date=DATE,modified=DATE,axis='sat',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月12日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
