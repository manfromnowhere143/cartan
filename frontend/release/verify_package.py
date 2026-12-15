from pathlib import Path
from html.parser import HTMLParser
import argparse,base64,hashlib,json,re,xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from source_identity import verify_identity
ROOT=Path(__file__).resolve().parents[1]
class Document(HTMLParser):
 def __init__(self,text):
  super().__init__();self.tags=[];self.feed(text)
 def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
def verify_discovery(static,locs,meta,config,check):
 from evolution import PREVIEWS
 origin=meta['origin']
 policy=config['routes'][0]['headers']['Content-Security-Policy']
 titles,descriptions=set(),set()
 check('crawler sitemap location',(static/'robots.txt').read_text().splitlines()==[
  'User-agent: *','Allow: /','','Sitemap: '+origin+'/sitemap.xml'])
 for url in locs:
  route=urlsplit(url).path
  head=(static/route.lstrip('/')/'index.html').read_text().split('</head>',1)[0]
  tags=Document(head).tags
  def fields(key):
   return [a['content'] for t,a in tags if t=='meta' and (a.get('name') or a.get('property'))==key]
  title=re.findall('<title>(.*?)</title>',head)
  description=fields('description')
  check(route+' discoverable canonical URL',[a.get('href') for t,a in tags if t=='link' and a.get('rel')=='canonical']==[url] and fields('og:url')==[url])
  check(route+' single descriptive title',len(title)==1 and title[0] not in titles and title==fields('og:title')==fields('twitter:title'))
  check(route+' single description',len(description)==1 and description[0] not in descriptions and description==fields('og:description')==fields('twitter:description'))
  titles.update(title);descriptions.update(description)
  check(route+' permits large previews',len(fields('robots'))==1 and {'index','follow','max-image-preview:large'}<=set(fields('robots')[0].split(',')))
  scripts=re.findall(r'<script id="structured-data" type="application/ld\+json">(.*?)</script>',head,re.S)
  check(route+' one authorized graph',len(scripts)==1 and 'sha256-'+base64.b64encode(hashlib.sha256(scripts[0].encode()).digest()).decode() in policy)
  data=json.loads(scripts[0])['@graph'][-1]
  check(route+' author and project',fields('author')==['Daniel Wahnich'] and data['author']['@id']=='https://danielwahnich.dev/#person' and data['about']['@id']==origin+'/#project' and data['url']==url and [data['name']]==title and [data['description']]==description)
  if route in PREVIEWS:
   image,caption=PREVIEWS[route]
   jpg=(static/image.lstrip('/')).read_bytes()
   check(route+' 1200 by 630 preview',jpg.startswith(b'\xff\xd8') and any(marker+b'\x00\x11\x08\x02\x76\x04\xb0' in jpg for marker in [b'\xff\xc0',b'\xff\xc2']) and fields('og:image:width')==['1200'] and fields('og:image:height')==['630'])
   check(route+' same illustration and label',fields('og:image')==fields('twitter:image')==[origin+image] and fields('og:image:alt')==fields('twitter:image:alt')==[caption] and data['primaryImageOfPage']['url']==origin+image)

def verify(package):
 package=package.resolve()
 meta=json.loads((ROOT/'seo.json').read_text());static=package/'.vercel/output/static';config=json.loads((package/'.vercel/output/config.json').read_text());receipt=json.loads((package/'release-manifest.json').read_text());checks=[]
 def check(name,condition):
  checks.append({'name':name,'pass':bool(condition)})
  if not condition:raise AssertionError(name)
 check('source and deterministic release identity',verify_identity(receipt,ROOT))
 check('exact public file allowlist',set(receipt['files'])=={str(p.relative_to(static)) for p in static.rglob('*') if p.is_file()})
 check('sealed routing configuration',hashlib.sha256((package/'.vercel/output/config.json').read_bytes()).hexdigest()==receipt['config_sha256'])
 check('eight real routes',len(meta['pages'])==8)
 titles=[];descs=[]
 for view,p in meta['pages'].items():
  raw=(static/p['path'].lstrip('/')/'index.html').read_text();d=Document(raw);url=meta['origin']+p['path'];titles.append(re.search(r'<title>(.*?)</title>',raw)[1]);descs.append(p['description'])
  check(view+' canonical',[(a.get('href')) for t,a in d.tags if t=='link' and a.get('rel')=='canonical']==[url])
  metas=lambda key,value:[a.get('content') for t,a in d.tags if t=='meta' and a.get(key)==value]
  check(view+' exact title',len(re.findall(r'<title\b',raw.split('</head>',1)[0]))==1 and titles[-1]==p['title'])
  check(view+' exact description',metas('name','description')==[p['description']])
  check(view+' indexable robots',metas('name','robots')==['index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1'])
  check(view+' share identity',metas('property','og:url')==[url] and metas('property','og:title')==[p['title']] and metas('name','twitter:title')==[p['title']])
  preview,label=meta['image'],meta['imageAlt']
  if view=='question' and receipt.get('evolution_release'):
   from evolution import PREVIEWS
   preview,label=PREVIEWS['/research/']
  check(view+' share image and truthful label',metas('property','og:image')==[meta['origin']+preview] and metas('property','og:image:alt')==[label] and metas('name','twitter:image:alt')==[label])
  if view=='question' and receipt.get('research_release'):
   graph=re.search(r'<script id="structured-data" type="application/ld\+json">(.*?)</script>',raw,re.S)[1]
   check('research identity and CSP',json.loads(graph)['@graph'][-1]['url']==url and 'sha256-'+base64.b64encode(hashlib.sha256(graph.encode()).digest()).decode() in config['routes'][0]['headers']['Content-Security-Policy'])
   check('research is a standalone document with one h1',len(re.findall(r'<h1\b',raw))==1 and 'id="research"' in raw and '/research/study.css' in raw and '/app.mjs' not in raw)
   links={a.get('href') for t,a in d.tags if t=='a'}
   check('research links to laboratory case and own corpus',any((link or '').split('#',1)[0]=='/laboratory/upgrade/?step=commission' for link in links) and sum(bool(re.search('github.com/.+/cartan/(tree|blob)/[a-f0-9]{40}/',link or '')) for link in links)>=8)
   check('research two native disclosures',sum(t=='details' for t,a in d.tags)==2)
   check('research sources disclose physical limits','not measurements from hardware or flight' in raw and 'Hardware not acquired. Study not run.' in raw)
   check('research preserves old query routes',all(any(r.get('src')=='/research/' and r.get('dest')=='/research/workspace.html' and r.get('has')==[{'type':'query','key':key}] for r in config['routes']) for key in ['part','panel','camera','az','el','layout','render','notes']))
   check('legacy research retains original workspace','data-view="question"' in (static/'research/workspace.html').read_text())
   raw=(static/'research/workspace.html').read_text();d=Document(raw)
  check(view+' all routes have native crawlable links',{p['path'] for p in meta['pages'].values()}<={urlsplit(a.get('href','')).path for t,a in d.tags if t=='a'})
  check(view+' active static content',[a.get('data-view') for t,a in d.tags if t=='section' and 'surface' in a.get('class','') and 'hidden' not in a]==[view])
  check(view+' semantic heading',bool(re.search(r'<section[^>]*data-view="'+view+r'"[^>]*>.*?<h1\b',raw,re.S)))
  if view!='home':check(view+' static return path',any(t=='a' and a.get('id')=='view-back' and 'hidden' not in a for t,a in d.tags))
  graph=re.search(r'<script id="structured-data" type="application/ld\+json">(.*?)</script>',raw,re.S)[1]
  check(view+' graph identity',json.loads(graph)['@graph'][-1]['url']==url)
  primary=json.loads(graph)['@graph'][-1].get('primaryImageOfPage')
  active=re.search(r'<section[^>]*data-view="'+view+r'"[^>]*>(.*?)</section>',raw,re.S)[1]
  check(view+' primary image matches visible content',bool(primary and urlsplit(primary['url']).path in active) if view in ('home','vision') else primary is None)
  digest="sha256-"+base64.b64encode(hashlib.sha256(graph.encode()).digest()).decode()
  check(view+' CSP covers structured data',digest in config['routes'][0]['headers']['Content-Security-Policy'])
  theme=re.search(r'<script id="theme-init">(.*?)</script>',raw,re.S)[1]
  theme_hash='sha256-'+base64.b64encode(hashlib.sha256(theme.encode()).digest()).decode()
  check(view+' CSP covers theme without unsafe-inline',theme_hash in config['routes'][0]['headers']['Content-Security-Policy'] and 'unsafe-inline' not in config['routes'][0]['headers']['Content-Security-Policy'])
  check(view+' light default before scripts',any(t=='html' and a.get('data-theme')=='light' for t,a in d.tags))
  check(view+' stable native appearance switch',any(t=='button' and a.get('id')=='theme-toggle' and a.get('role')=='switch' and a.get('aria-label')=='Dark appearance' and a.get('aria-checked')=='false' and 'hidden' in a for t,a in d.tags))
  check(view+' scene uses shared focus policy',any(a.get('id')=='spatial-viewport' and 'data-focus-surface' in a for t,a in d.tags))
  check(view+' theme resolves before styles',raw.index('id="theme-init"')<raw.index('rel="stylesheet"'))
  check(view+' one theme-color metadata',sum(t=='meta' and a.get('name')=='theme-color' for t,a in d.tags)==1)
  check(view+' no filesystem URLs','/Users/' not in raw and 'file://' not in raw)
  check(view+' deferred hero source',all('src' not in a and 'loop' in a and 'playsinline' in a and 'muted' in a for t,a in d.tags if t=='video' and a.get('id')=='hero-video'))
  for t,a in d.tags:
   for key in ('src','href','srcset','poster'):
    value=a.get(key,'')
    if value.startswith('/'):
     path=urlsplit(value).path;resolved=static/path.lstrip('/')
     check(view+' local reference '+value,resolved.exists() or path in [p['path'] for p in meta['pages'].values()])
 check('unique titles/descriptions',len(set(titles))==8 and len(set(descs))==8)
 sitemap=ET.parse(static/'sitemap.xml');locs=[n.text for n in sitemap.findall('.//{*}loc')]
 expected={meta['origin']+p['path'] for p in meta['pages'].values()}
 if receipt.get('evolution_release'):
  import evolution
  expected.update(meta['origin']+p for p in ('/laboratory/upgrade/','/evolution/'))
  evolution.verify(site=static,config=config,check=check,receipt=receipt)
  verify_discovery(static,locs,meta,config,check)
 check('exact sitemap scope',set(locs)==expected and len(locs)==len(expected))
 check('robots permits render resources','Allow: /' in (static/'robots.txt').read_text())
 if receipt.get('evolution_release'):
  dates={e.findtext('{*}loc'):e.findtext('{*}lastmod') for e in sitemap.findall('{*}url') if e.findtext('{*}lastmod')}
  check('dates limited to material edits',dates=={meta['origin']+url:date for url,date in [('/','2026-12-15'),('/research/','2026-12-15'),('/evolution/','2026-12-15'),('/laboratory/upgrade/','2026-12-15')]})
 else:
  check('no fabricated freshness',not sitemap.findall('.//{*}lastmod'))
 check('404 noindex','noindex' in (static/'404.html').read_text() and config['routes'][-1]['status']==404)
 check('404 shares default and saved appearance','data-theme="light"' in (static/'404.html').read_text() and theme in (static/'404.html').read_text() and '/theme.css' in (static/'404.html').read_text())
 check('preview noindex',any(r.get('missing') and r.get('headers',{}).get('X-Robots-Tag')=='noindex, nofollow' for r in config['routes']))
 check('no private/obsolete artifacts',not any(p in '/'.join(receipt['files']) for p in ['qa/','docs/','.env','memory/','hero-loop','film-review.mp4','validate.py']))
 for rel,value in receipt['files'].items():check('sealed bytes '+rel,hashlib.sha256((static/rel).read_bytes()).hexdigest()==value['sha256'] and (static/rel).stat().st_size==value['bytes'])
 for rel in receipt['files']:
  if rel.endswith('.mjs'):
   for imported in re.findall(r'''(?:from\s+|import\s*\()\s*['"](\.[^'"]+)['"]''',(static/rel).read_text()):
    dependency=(static/rel).parent/imported
    check('published module dependency '+rel+' → '+imported,dependency.resolve().is_relative_to(static.resolve()) and dependency.is_file())
 for rel in ['vendor/cartan/v1/fixture.json','assets/cartan-logo.png','assets/cartan-home-mark.png','assets/scenes/assembly.png']+[str(p.relative_to(ROOT)) for p in (ROOT/'assets/cartan').glob('*') if p.name!='CARTAN-Built-to-Change-Revised-Silent-21s-1080p.mp4']:check('source asset bytes '+rel,(ROOT/rel).read_bytes()==(static/rel).read_bytes())
 check('artifact bound',receipt['bytes']<31*1024**2)
 return checks
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('package',type=Path);a=p.parse_args();checks=verify(a.package);(a.package/'package-verification.json').write_text(json.dumps(checks,indent=2)+'\n');print(f'{len(checks)} package assertions passed')
