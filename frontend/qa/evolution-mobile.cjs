// Exercise mobile browser engines serially. Native devices are separate evidence.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const path=require('node:path');
const root=new URL(process.argv[2]||'http://127.0.0.1:4741/');
if(root.hostname!=='127.0.0.1'&&root.origin!=='https://cartan.danielwahnich.dev')throw Error('Unreviewed origin');
const url=rel=>new URL(rel,root).href;
const shot=async(p,name)=>{
 if(process.env.CAPTURE&&!name.startsWith('webkit'))await p.screenshot({path:path.join(process.env.CAPTURE,name+'.jpg'),quality:90,scale:'css',caret:'initial'});
};
async function test(engine,name){
 // A fresh temporary profile is required to assess installability outside private mode.
 const engineHost=name==='webkit'?await engine.launch({headless:true}):null;
 const settings={
     ...(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disable-component-update','--disk-cache-size=1048576']} : {}),
     viewport:{width:390,height:844},isMobile:true,hasTouch:true,
     deviceScaleFactor:2,reducedMotion:'reduce',serviceWorkers:'allow'};
 const ctx=engineHost?await engineHost.newContext(settings):await engine.launchPersistentContext('',{headless:true,...settings});
 try{
   const errors=[];
   await ctx.addInitScript(()=>{
     window.violations=[];
     document.addEventListener('securitypolicyviolation',e=>window.violations.push(e.effectiveDirective+' '+e.blockedURI));
   });
   function monitor(p){
     p.setDefaultTimeout(11500);
     p.on('requestfailed',req=>{if(!/ABORTED|cancelled|Load request cancelled/i.test(req.failure()?.errorText||''))errors.push([new URL(req.url()).pathname,req.failure()?.errorText.slice(0,80)])});
     p.on('pageerror',e=>errors.push([p.url(),e.message]));
     p.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url())});
     p.on('console',m=>{if(m.type()==='error')console.log(name,'console',m.text().slice(0,155))});
   }
   let p=await ctx.newPage();
   monitor(p);
   await p.goto(root.href);
   await p.locator('#hero-title').waitFor();
   assert.equal(await p.locator('#hero-video').getAttribute('src'),null);
   assert.deepEqual(await p.evaluate(()=>window.violations),[]);
   await p.locator('.home-nav a:last-child').tap();
   await p.locator('body[data-ready]').waitFor();
   const ready=await p.locator('body').getAttribute('data-ready');
   console.log(name,'mobile 3D',ready);
   await shot(p,name+'-mobile');
   await p.locator('#compare').tap();await p.locator('#wipe-position').waitFor();
   await p.locator('[data-step="2"]').tap();
   await p.locator('#explore').tap();
   assert.equal(await p.locator('#parts').inputValue(),'cooling');
   await p.locator('#related').tap();assert.match(p.url(),/study=heat/);
   await p.locator('#choices button:nth-child(2)').tap();
   assert.equal(await p.locator('#value').textContent(),'25.6');
   await p.locator('[data-study="alignment"]').tap();
   await p.locator('#choices button:last-child').tap();
   assert.match(await p.locator('#bars').textContent(),/6 of 6/);
   await p.locator('#evidence').tap();
   await p.locator('#source-dialog button').tap();
   await p.locator('nav [data-go="evolution"]').tap();
   await p.locator('#compare').tap();
   await shot(p,name+'-compare');
   assert.deepEqual(await p.evaluate(()=>window.violations),[]);
   await p.waitForFunction(()=>navigator.serviceWorker.controller?.scriptURL.endsWith('/cartan-sw.js'));
   const cached=await p.evaluate(async()=>{
     const name=(await caches.keys()).find(k=>k.startsWith('cartan-orbit:'));
     const entries=await (await caches.open(name)).keys();
     return entries.map(r=>new URL(r.url).pathname);
   });
   if(!cached.includes('/evolution/'))console.log('Cache missing shell',cached,await p.evaluate(()=>caches.keys()));
   assert.ok(cached.includes('/evolution/'));assert.ok(cached.includes('/'));
   assert.ok(!cached.some(item=>item.endsWith('.mp4')||item.includes('/laboratory/upgrade/')));
   for(const [width,height] of [[320,568],[430,932],[844,390]]){
     await p.setViewportSize({width,height});
     await p.locator('nav [data-go="assembly"]').tap();
     await p.locator('#parts').selectOption('compute');
     await p.locator('#dismiss').tap();
     await p.locator('nav [data-go="evolution"]').tap();
     await p.locator('[data-step="3"]').tap();
     await p.evaluate(()=>window.scrollTo(0,0));
     const measures=await p.evaluate(()=>({
       viewport:innerWidth,extent:document.documentElement.scrollWidth,
       body:document.querySelector('.intro p').getBoundingClientRect().bottom,
       bar:document.querySelector('#sequence').getBoundingClientRect().top,
       main:document.querySelector('.actions').getBoundingClientRect().bottom,
       white:[...document.querySelectorAll('.intro h1,.intro p,nav a,#phases button,.count,#figure-status,#share,.action,#compare')].every(n=>getComputedStyle(n).color==='rgb(255, 255, 255)')
     }));
     assert.ok(measures.extent<=width+2 && measures.viewport===width,name+' viewport '+JSON.stringify(measures));
     assert.ok(measures.white);assert.ok(measures.main<measures.bar);
     await shot(p,name+'-'+width);
   }
   if(name==='chromium'){
     await p.setViewportSize({width:390,height:844});
     const cdp=await ctx.newCDPSession(p);
     const {installabilityErrors}=await cdp.send('Page.getInstallabilityErrors');
     console.log('Chromium installability',JSON.stringify(installabilityErrors));
     assert.deepEqual(installabilityErrors,[]);
     await p.locator('nav [data-go="assembly"]').tap();
     await p.locator('#reset').tap();
     const r=await p.locator('#model').boundingBox();
     const touch=(type,points)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:points.map(([x,y],id)=>({x,y,id}))});
     const x=r.x+r.width/2,y=r.y+r.height/2;
     await touch('touchStart',[[x-30,y],[x+30,y]]);
     await touch('touchMove',[[x-63,y],[x+63,y]]);
     await touch('touchEnd',[]);
     await p.waitForFunction(()=>[...document.querySelectorAll('#names button')].every(n=>n.hidden));
     await p.locator('#reset').tap();await p.locator('#names button:visible').first().waitFor();
     await touch('touchStart',[[x,y]]);await touch('touchMove',[[x-45,y+7]]);await touch('touchEnd',[]);
     await p.waitForFunction(()=>document.querySelector('#angle').value==='free');
     await p.locator('#reset').tap();
     assert.equal(await p.locator('#parts').inputValue(),'');
     console.log('Passed two-contact pinch, one-contact orbit and reset');
   }
   const deadOrigin=process.env.WITHDRAW && name==='webkit' && root.hostname==='127.0.0.1';
   const simulateNetwork=async offline=>{
     if(deadOrigin){
       const fs=require('node:fs');
       if(offline)fs.writeFileSync(process.env.WITHDRAW,'stop');
       else fs.unlinkSync(process.env.WITHDRAW);
       const result=await fetch(root.href).catch(()=>null);
       assert.equal(result?.status||0,offline?0:200);
     }else await ctx.setOffline(offline);
   };
   await p.close();
   await simulateNetwork(true);
   p=await ctx.newPage();monitor(p);
   await p.goto(url('/evolution/?view=laboratory&study=alignment&angle=90&layout=triangle'));
   await p.locator('body[data-ready]').waitFor();
   assert.equal(await p.locator('#value').textContent(),'1.41');
   await p.locator('nav [data-go=evolution]').tap();await p.locator('#compare').tap();
   await p.locator('.brand').tap();await p.locator('#hero-title').waitFor();
   await p.locator('.home-nav a:first-child').tap();await p.locator('main#research').waitFor();
   await simulateNetwork(false);
   await p.goto(url('/laboratory/upgrade/?step=commission'));
   await p.waitForFunction(()=>navigator.serviceWorker.controller?.scriptURL.endsWith('/laboratory/upgrade/sw.js'));
   await simulateNetwork(true);
   try{
     await p.goto(url('/laboratory/upgrade/?step=abort'));
     await p.waitForFunction(()=>document.querySelector('#step-title').textContent.includes('no margin'));
     await p.locator('[data-evidence]').first().tap();
     await p.locator('#card[open]').waitFor();
     assert.equal(await p.locator('#card-title').getAttribute('data-pointer-focus'),'true');
     await p.locator('#close').tap();
     await p.locator('#card').waitFor({state:'hidden'});
     assert.deepEqual(await p.evaluate(()=>window.violations),[]);
     console.log(name,'separate upgrade application reopened offline on Abort with the evidence dialog and pointer handling');
   }finally{await simulateNetwork(false)}
   await p.goto(url('/evolution/'));await p.waitForFunction(()=>navigator.serviceWorker.controller?.scriptURL.endsWith('/cartan-sw.js'));
   assert.deepEqual(errors,[]);
   console.log(name, deadOrigin?'origin unavailable':'offline emulation', 'passed taps, layout, white type, CSP, '+cached.length+' cached assets, offline reopen and nested app');
 }finally{await ctx.close();await engineHost?.close()}
}
(async()=>{
 for(const [engine,name] of [[chromium,'chromium'],[webkit,'webkit']]){
   if(!process.env.ENGINE||process.env.ENGINE===name)await test(engine,name);
 }
})().catch(e=>{console.error(e);process.exitCode=1});
