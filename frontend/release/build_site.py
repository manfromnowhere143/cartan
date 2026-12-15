"""Build only the public CARTAN surface, with static HTML for each real route."""
from pathlib import Path
import argparse,base64,hashlib,html,json,re,shutil,subprocess
from source_identity import source_snapshot, seal
ROOT=Path(__file__).resolve().parents[1]
def compile_focus(static, folder, stem):
 # Resolve the shared CSS locally so no extra render-blocking fetch is needed.
 sheet=static/folder/(stem+'.css')
 ref="@import url('../focus-controls.css');"
 css=sheet.read_text()
 assert css.count(ref)==1, 'Expected shared focus policy'
 sheet.write_text(css.replace(ref,(ROOT/'focus-controls.css').read_text()))
 if folder=='laboratory/upgrade':
  # The nested application must remain functional without the parent cache.
  module=static/folder/'lab.mjs'
  ref="import {installFocusPresentation} from '../focus-presentation.mjs';"
  source=module.read_text()
  policy=(ROOT/'focus-presentation.mjs').read_text()
  assert source.count(ref)==1 and policy.count('export function installFocusPresentation')==1
  module.write_text(source.replace(ref,policy.replace('export function installFocusPresentation','function installFocusPresentation')))

def build(target, upgrade_preview=False, laboratory_release=False, research_release=False, evolution_release=False):
 research_release = research_release or evolution_release
 laboratory_release = laboratory_release or research_release
 upgrade_preview = upgrade_preview or laboratory_release
 inputs=source_snapshot(ROOT)
 target=target.resolve();target.mkdir(parents=True,exist_ok=True)
 assert not any(target.iterdir()),'Use an empty release directory; never replace an existing release'
 out=target/'.vercel/output';static=out/'static';static.mkdir(parents=True)
 meta=json.loads((ROOT/'seo.json').read_text());origin=meta['origin'];pages=meta['pages']
 runtime=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {SITE,graphFor} from "+json.dumps((ROOT/'routes.mjs').as_uri())+";console.log(JSON.stringify({site:SITE,graphs:Object.fromEntries(Object.keys(SITE.pages).map(v=>[v,graphFor(v)]))}))"],text=True))
 assert runtime['site']==meta,'Source/runtime metadata drift'
 parents=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {workspaceFromURL,workspaceURL,parentState} from "+json.dumps((ROOT/'workspace-state.mjs').as_uri())+";const pages="+json.dumps(pages)+";console.log(JSON.stringify(Object.fromEntries(Object.entries(pages).map(([v,p])=>[v,workspaceURL(parentState(workspaceFromURL(new URL(p.path,'https://cartan.danielwahnich.dev'))))]))))"],text=True))
 source=(ROOT/'index.html').read_text()
 bootstrap=re.search(r'<script id="theme-init">(.*?)</script>',source,re.S)[1]
 hashes=["'sha256-"+base64.b64encode(hashlib.sha256(bootstrap.encode()).digest()).decode()+"'"]
 for view,p in pages.items():
  text=source.replace('data-view="home"','data-view="'+view+'"',1).replace('<html lang="en"','<html class="has-router" lang="en"',1)
  def surface(m):
   tag=m[0];name=re.search(r'data-view="([^"]+)"',tag)[1]
   tag=re.sub(r'\sactive(?=[ "])','',tag)
   if name==view:tag=re.sub('class="([^"]+)"',lambda x:'class="'+x[1]+' active"',tag)
   else:tag=tag[:-1]+' hidden inert>'
   return tag
  text=re.sub(r'<section\b[^>]*class="surface\b[^>]*>',surface,text)
  if view!='home':
   pattern=r'(<section[^>]*data-view="'+view+r'".*?)(</section>)'
   text=re.sub(pattern,lambda m:re.sub(r'<h2(\b[^>]*>)(.*?)</h2>',r'<h1\1\2</h1>',m[1],count=1,flags=re.S)+m[2],text,flags=re.S)
   text=text.replace('<a href="/" id="view-back" hidden>', '<a href="'+html.escape(parents[view],quote=True)+'" id="view-back">')
   text=text.replace('<span class="control-label">Overview</span>','<span class="control-label">Return</span>')
   text=text.replace('<span id="view-context">SPACE SYSTEMS RESEARCH</span>','<span id="view-context">'+view.upper()+'</span>')
  url=origin+p['path'];esc=lambda v:html.escape(v,quote=True)
  graph=json.dumps(runtime['graphs'][view],ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
  hashes.append("'sha256-"+base64.b64encode(hashlib.sha256(graph.encode()).digest()).decode()+"'")
  metadata='\n'.join([
   '<title>'+esc(p['title'])+'</title>',
   '<meta name="description" content="'+esc(p['description'])+'">',
   '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
   '<link rel="canonical" href="'+url+'">',
   '<meta name="author" content="Daniel Wahnich">',
   '<meta property="og:type" content="website">','<meta property="og:site_name" content="CARTAN">','<meta property="og:locale" content="en_US">',
   '<meta property="og:title" content="'+esc(p['title'])+'">','<meta property="og:description" content="'+esc(p['description'])+'">','<meta property="og:url" content="'+url+'">',
   '<meta property="og:image" content="'+origin+meta['image']+'">','<meta property="og:image:width" content="1920">','<meta property="og:image:height" content="1080">','<meta property="og:image:alt" content="'+esc(meta['imageAlt'])+'">',
   '<meta name="twitter:card" content="summary_large_image">','<meta name="twitter:title" content="'+esc(p['title'])+'">','<meta name="twitter:description" content="'+esc(p['description'])+'">','<meta name="twitter:image" content="'+origin+meta['image']+'">','<meta name="twitter:image:alt" content="'+esc(meta['imageAlt'])+'">',
   '<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml" sizes="any">','<link rel="manifest" href="/site.webmanifest">',
   '<script id="structured-data" type="application/ld+json">'+graph+'</script>'
  ])
  text=re.sub(r'<title>.*?</title>|<meta name="description"[^>]*>|<link rel="icon"[^>]*>','',text)
  text=text.replace('</head>',metadata+'\n</head>')
  path=static/p['path'].lstrip('/')/'index.html';path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text)
  if research_release and view=='question':
   (path.parent/'workspace.html').write_text(text)
   research=(ROOT/'research-page'/'index.html').read_text()
   assert research.count('</head>')==1
   if evolution_release:
    research=research.replace('</head>', '<script type="module" src="/research/inspect.mjs"></script>\n</head>')
    shutil.copyfile(ROOT/'research-page'/'inspect.mjs',path.parent/'inspect.mjs')
    # Standalone documents use their own visible illustration in search and social previews.
    metadata='\n'.join(line for line in metadata.splitlines() if line.startswith(
     ('<title>', '<meta name="description"', '<meta name="robots"', '<link rel="icon"', '<link rel="manifest"')))
   path.write_text(research.replace('</head>',metadata+'\n</head>'))
   # The legacy research-only preview predates the full Observatory. Include
   # its two illustration assets and point optional exploration at the live site.
   if not evolution_release:
    path.write_text(path.read_text().replace('href="/evolution/', 'href="'+origin+'/evolution/'))
    (static/'evolution').mkdir()
    for name in ('orbit-sky.webp','orbit-3.webp'):
     shutil.copyfile(ROOT/'evolution'/name, static/'evolution'/name)
   for asset in ['study.css','study.mjs','globe.mjs','land.mjs']:
    shutil.copyfile(ROOT/'research-page'/asset,path.parent/asset)
 assets=['home-refinement.css','lab-refinement.css','scene-picking.mjs','workspace.css','workspace-shell.mjs','scene-annotation.mjs','style.css','interior.css','theme.css','theme.mjs','workspace-state.mjs','scene-geometry.mjs','spatial-scene.mjs','webgl-scene.mjs','app.mjs','adapter.mjs','contract-adapter.mjs','hero-controller.mjs','focus-presentation.mjs','routes.mjs','assets/cartan-logo.png','assets/cartan-home-mark.png','assets/scenes/assembly.png','assets/icons/favicon.svg','vendor/cartan/v1/fixture.json']
 assets += ['assets/cartan/'+n for n in ['cartan-hero-desktop-720p.mp4','cartan-hero-mobile-540p.mp4','cartan-hero-poster.jpg','cartan-hero-poster-mobile.jpg','cartan-hero-opening-720p.webp','cartan-hero-opening-540p.webp']]
 for rel in assets:
  dest=static/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,dest)
 if upgrade_preview:
  # Stage the Laboratory slice without changing any existing page or asset.
  lab_source=ROOT/'upgrade-lab'
  lab_assets=['index.html','lab.css','lab.mjs','model.mjs','case-data.mjs','pwa.mjs','sw.js','manifest.webmanifest']
  lab_assets.extend(str(p.relative_to(lab_source)) for p in sorted((lab_source/'icons').glob('*.png')))
  # Inline the exact opening frame so the static response and the enhanced
  # walkthrough do not paint different spacecraft on the first visit.
  frame=subprocess.check_output(['node','--input-type=module','-e',
    "import {frameMarkup} from "+json.dumps((lab_source/'model.mjs').as_uri())+";process.stdout.write(frameMarkup())"],text=True)
  lab_dest=static/'laboratory/upgrade'
  for rel in lab_assets:
   dest=lab_dest/rel;dest.parent.mkdir(parents=True,exist_ok=True)
   if rel=='sw.js':
    worker_template=(lab_source/rel).read_text()
    assert worker_template.count('LAB_BUILD_REVISION')==1,'Offline shell revision marker changed'
   elif rel=='index.html':
    opening='<!-- Opening overview, generated from model.mjs -->'
    text=(lab_source/rel).read_text()
    assert text.count(opening)==1 and frame.startswith('<polygon ')
    text=text.replace(opening,frame)
    if evolution_release:
     text=text.replace('content="noindex,nofollow"', 'content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"')
    elif laboratory_release:
     text=text.replace('<meta name="robots" content="noindex,nofollow">','<meta name="robots" content="index,follow"><link rel="canonical" href="'+origin+'/laboratory/upgrade/">')
    dest.write_text(text)
   else:shutil.copyfile(lab_source/rel,dest)
 if laboratory_release:
  # Keep homepage HTML, appearance, and media byte-identical. Change only the
  # two public Laboratory navigation destinations when the new route ships.
  app=static/'app.mjs'
  app_text=app.read_text()+"\n"+(ROOT/'upgrade-lab'/'public-entry.js').read_text()
  if research_release:
   # A standalone canonical Research document, not an old SPA view inserted
   # on navigation. Workspace state and legacy links still work when addressed.
   start="const view=linkedView(url);if(!routes[view])return;\n  event.preventDefault();"
   assert app_text.count(start)==1
   app_text=app_text.replace(start,start.replace("if(!routes[view])return;","if(!routes[view]||(view==='question'&&!url.search&&!url.hash))return;"))
  app.write_text(app_text)
  legacy=static/'laboratory'/'index.html'
  document=legacy.read_text()
  assert document.count('<main id="main"')==1,'Legacy Laboratory entry changed'
  legacy.write_text(document.replace('<main id="main"','<noscript><p><a href="/laboratory/upgrade/">Open the upgrade Laboratory</a></p></noscript><main id="main"'))
 (static/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+origin+'/sitemap.xml\n')
 (static/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+origin+p['path']+'</loc></url>\n' for p in pages.values())+'</urlset>\n')
 (static/'site.webmanifest').write_text(json.dumps({'id':'/','name':'CARTAN — Spacecraft serviceability research','short_name':'CARTAN','start_url':'/','scope':'/','display':'browser','background_color':'#ffffff','theme_color':'#ffffff','icons':[{'src':'/assets/icons/favicon.svg','sizes':'any','type':'image/svg+xml','purpose':'any'}]},indent=2)+'\n')
 (static/'llms.txt').write_text('# CARTAN\n\n> Spacecraft serviceability research by Daniel Wahnich.\n\n## Research boundaries\n\nThe public interface presents proposed methods, concept imagery and an explicitly synthetic fixture. It does not establish flight hardware, validated mechanics, physical safety or comparative performance. Missing and unmeasured outcomes are not zero.\n\n## Pages\n\n'+''.join('- ['+p['title']+']('+origin+p['path']+'): '+p['description']+'\n' for p in pages.values())+'\nThis optional machine-readable guide is not a ranking mechanism or evidence source.\n')
 (static/'404.html').write_text('<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="theme-color" content="#ffffff"><script id="theme-init">'+bootstrap+'</script><title>Page not found — CARTAN</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/theme.css"></head><body><main class="workspace"><p class="eyebrow">CARTAN / 404</p><h1>This page is not here.</h1><p><a class="action" href="/">Return to CARTAN</a></p></main></body></html>')
 if evolution_release:
  import evolution
  evolution.extend(static,meta,runtime['graphs']['home'],hashes)
 if research_release:compile_focus(static,'research','study')
 if evolution_release:compile_focus(static,'evolution','study')
 if upgrade_preview:
  compile_focus(static,'laboratory/upgrade','lab')
  # Include every final response, including compiled controls and JSON-LD.
  lab_revision=hashlib.sha256(worker_template.encode())
  for item in sorted(lab_dest.rglob('*')):
   if item.is_file() and item.name!='sw.js':
    lab_revision.update(item.relative_to(lab_dest).as_posix().encode()+b'\0'+hashlib.sha256(item.read_bytes()).digest())
  (lab_dest/'sw.js').write_text(worker_template.replace('LAB_BUILD_REVISION',lab_revision.hexdigest()[:20]))
 if evolution_release:(static/'cartan-sw.js').write_text(evolution.worker_source(static))
 csp="default-src 'none'; script-src 'self' "+' '.join(hashes)+"; style-src 'self'; img-src 'self' data:; media-src 'self'; connect-src 'self'; font-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'; upgrade-insecure-requests"
 if evolution_release:csp+="; worker-src 'self'"
 routes=[{'src':'/.*','headers':{'Content-Security-Policy':csp,'X-Content-Type-Options':'nosniff','Referrer-Policy':'strict-origin-when-cross-origin','Permissions-Policy':'camera=(), microphone=(), geolocation=(), payment=()','Strict-Transport-Security':'max-age=31536000','Cache-Control':'public, max-age=0, must-revalidate'},'continue':True},
 {'src':'/.*','missing':[{'type':'host','value':'cartan.danielwahnich.dev'}],'headers':{'X-Robots-Tag':'noindex, nofollow'},'continue':True},
 {'src':'/vendor/.*','headers':{'X-Robots-Tag':'noindex','Cache-Control':'public, max-age=3600'},'continue':True},
 {'src':'/assets/.*','headers':{'Cache-Control':'public, max-age=0, must-revalidate'},'continue':True}]
 for p in pages.values():
  path=p['path'];routes.append({'src':path+'index\\.html','status':308,'headers':{'Location':path}})
  if path!='/':routes.append({'src':path.rstrip('/'),'status':308,'headers':{'Location':path}})
  if research_release and path=='/research/':
   # Query-bearing links to the old workbench still render that state.
   for key in ['part','panel','camera','az','el','layout','render','notes']:
    routes.append({'src':path,'has':[{'type':'query','key':key}], 'dest':'/research/workspace.html','headers':{'X-Robots-Tag':'noindex, follow'}})
   routes.append({'src':r'/research/workspace\.html','headers':{'X-Robots-Tag':'noindex, follow'},'continue':True})
  routes.append({'src':path,'dest':path+'index.html'})
 if upgrade_preview:
  lab_path='/laboratory/upgrade/'
  lab_headers={'Content-Security-Policy':csp if evolution_release else csp+"; worker-src 'self'"}
  if not laboratory_release:lab_headers['X-Robots-Tag']='noindex, nofollow'
  routes.extend([{'src':lab_path+'.*','headers':lab_headers,'continue':True},
   {'src':lab_path.rstrip('/'),'status':308,'headers':{'Location':lab_path}},
   {'src':lab_path+'index\\.html','status':308,'headers':{'Location':lab_path}},
   {'src':lab_path,'dest':lab_path+'index.html'}])
 if evolution_release:evolution.add_routes(routes)
 routes.extend([{'handle':'filesystem'},{'src':'/.*','status':404,'dest':'/404.html','headers':{'X-Robots-Tag':'noindex'}}])
 (out/'config.json').write_text(json.dumps({'version':3,'routes':routes},indent=2)+'\n')
 (target/'vercel.json').write_text('{"framework":null}\n')
 files={str(p.relative_to(static)):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(static.rglob('*')) if p.is_file()}
 receipt={'origin':origin,'pages':[p['path'] for p in pages.values()],'research_release':research_release,'files':files,'bytes':sum(x['bytes'] for x in files.values()),'config_sha256':hashlib.sha256((out/'config.json').read_bytes()).hexdigest()}
 if inputs != source_snapshot(ROOT):raise ValueError('Source changed during build')
 options={'upgrade_preview':upgrade_preview,'laboratory_release':laboratory_release,'research_release':research_release}
 if evolution_release:
  options['evolution_release']=True
  receipt['evolution_release']=True
 receipt=seal(receipt,inputs,options)
 (target/'release-manifest.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print(json.dumps({'package':str(target),'pages':len(pages),'files':len(files),'bytes':receipt['bytes']},indent=2))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('target',type=Path);parser.add_argument('--upgrade-preview',action='store_true');parser.add_argument('--laboratory-release',action='store_true');parser.add_argument('--research-release',action='store_true');parser.add_argument('--evolution-release',action='store_true');args=parser.parse_args();build(args.target,args.upgrade_preview,args.laboratory_release,args.research_release,args.evolution_release)
