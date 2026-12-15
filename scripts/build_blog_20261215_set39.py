"""Source capture and assembly for the December 15 set-39 batch (morimachi).
Adapted from build_blog_20261213_set37.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261215-set39'
DATE='2026-12-15'
META=ROOT/'data/blog-batch-20261215-set39.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'nyusatsu-a':['森町「森町一般競争(指名競争)入札参加資格審査申請の受付について」','https://www.town.morimachi.shizuoka.jp/gyosei/sangyo_shigoto/nyusatsu_keiyaku/5822.html'],
'nyusatsu-b':['森町「令和8年度 森町一般競争（指名競争）入札参加資格者登録名簿」','https://www.town.morimachi.shizuoka.jp/gyosei/sangyo_shigoto/nyusatsu_keiyaku/6714.html'],
'nyusatsu-c':['森町「電子入札の実施について」','https://www.town.morimachi.shizuoka.jp/gyosei/sangyo_shigoto/nyusatsu_keiyaku/3484.html'],
'nyusatsu-d':['森町「申請の手引き（建設工事）」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/tebiki1.pdf'],
'hojin-a':['森町「法人町民税とは」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/zeikin/hojinchominzei/1363.html'],
'hojin-b':['森町「法人町民税に関する届出書について」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/zeikin/hojinchominzei/1376.html'],
'hojin-c':['森町「法人町民税のよくある質問」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/zeikin/hojinchominzei/1349.html'],
'funin-a':['森町「不妊治療費助成事業」','https://www.town.morimachi.shizuoka.jp/gyosei/kosodate_kyoiku/ninshin_shussan/funinchiryohijoseijigyo/1187.html'],
'funin-b':['森町「不妊治療費（先進医療）助成制度」','https://www.town.morimachi.shizuoka.jp/gyosei/kosodate_kyoiku/teate_josei/5333.html'],
'kyodo-a':['森町「森町協働まちづくり推進事業補助金活用事例集について」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/machizukuri/3621.html'],
'kyodo-b':['森町「森町協働まちづくり推進事業費補助金交付要綱」','https://www.town.morimachi.shizuoka.jp/material/files/group/2/morimachikyoudoumachidukurihojyokinnkouhuyoukou.pdf']}
def fetch_sources():
 OUT.mkdir(parents=True,exist_ok=True)
 def fetch(k):
  url=SOURCES[k][1]
  try:
   op=urllib.request.build_opener()
   with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:data=r.read();status=r.status;final=r.url
   (OUT/f'source-{k}.bin').write_bytes(data)
   if data[:5]==b'%PDF-':
    import fitz as _fitz
    _doc=_fitz.open(stream=data,filetype='pdf')
    (OUT/f'source-{k}.txt').write_text('\n'.join(_pg.get_text() for _pg in _doc),encoding='utf8')
   else:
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
  row.update(date=DATE,modified=DATE,axis='sat',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月15日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
