// Serve two sealed packages at a single ephemeral loopback origin. One profile,
// one tab retained during installation, then a cold offline reopen.
const {chromium}=require('playwright-core');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const http=require('node:http');
const path=require('node:path');
const {once}=require('node:events');
const {createHash}=require('node:crypto');
const types={js:'text/javascript',mjs:'text/javascript',html:'text/html',css:'text/css',svg:'image/svg+xml',
  json:'application/json',png:'image/png',webp:'image/webp',jpg:'image/jpeg',webmanifest:'application/manifest+json'};
function site(dir) {
  const meta=JSON.parse(fs.readFileSync(path.resolve(dir,'release-manifest.json')));
  assert.equal(meta.origin,'https://cartan.danielwahnich.dev');
  const files=new Map();
  for(const [name,record] of Object.entries(meta.files)){
    const file=path.resolve(dir,'.vercel/output/static',name);
    assert.ok(file.startsWith(path.resolve(dir,'.vercel/output/static')+path.sep));
    const content=fs.readFileSync(file);
    assert.equal(createHash('sha256').update(content).digest('hex'),record.sha256,name);
    files.set('/'+name.replace(/index\.html$/,''),{file,mime:types[name.split('.').at(-1)]||'application/octet-stream'});
  }
  return files;
}
(async()=>{
  const [previous,next]=process.argv.slice(2).map(site);
  const researchUpdate=next.has('/research/inspect.mjs');
  let current=previous;
  const server=http.createServer((req,res)=>{
    const row=current.get(req.url.split('?')[0]);
    if(!row){res.writeHead(404);res.end();return}
    res.writeHead(200,{'Content-Type':row.mime,'Cache-Control':'no-cache, must-revalidate'});
    res.end(fs.readFileSync(row.file));
  });
  server.listen(0,'127.0.0.1');await once(server,'listening');
  const url='http://127.0.0.1:'+server.address().port+'/evolution/?view=laboratory&study=heat&material=1';
  let browser;
  try{
    browser=await chromium.launch({executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']});
    const ctx=await browser.newContext({reducedMotion:'reduce'});
    ctx.setDefaultTimeout(15000);
    const p=await ctx.newPage();await p.goto(url);
    await p.waitForFunction(()=>navigator.serviceWorker.controller && document.querySelector('#value').textContent==='25.6');
    assert.equal(await p.locator('#focus-view').count(),Number(fs.readFileSync(previous.get('/evolution/').file,'utf8').includes('id="focus-view"')));
    const revisions=page=>page.evaluate(async()=>(await caches.keys()).filter(k=>k.startsWith('cartan-orbit:')));
    const old=await revisions(p);assert.equal(old.length,1);
    const installation=ctx.waitForEvent('serviceworker');
    current=next;
    await p.evaluate(async()=>{await (await navigator.serviceWorker.ready).update()});
    await p.waitForFunction(async()=>!!(await navigator.serviceWorker.ready).waiting);
    assert.equal((await revisions(p)).length,2);
    assert.equal(await p.locator('#value').textContent(),'25.6');
    const css=await p.evaluate(()=>fetch('/evolution/study.css').then(r=>r.text()));
    assert.equal(css,fs.readFileSync(previous.get('/evolution/study.css').file,'utf8'));
    assert.equal(await p.locator('#focus-view').count(),Number(fs.readFileSync(previous.get('/evolution/').file,'utf8').includes('id="focus-view"')));
    if(researchUpdate){
      // The worker intentionally handles HTML only on navigation. Exercise
      // a real second client while the previous study keeps control.
      const reader=await ctx.newPage();
      const response=await reader.goto(new URL('/research/',url).href);
      assert.ok(response.fromServiceWorker());
      assert.equal(await response.text(),fs.readFileSync(previous.get('/research/').file,'utf8'));
      await reader.close();
    }
    // Closing the final old tab triggers activation asynchronously. Wait for
    // that real lifecycle boundary before launching the installed app offline.
    const replacement=await installation;
    await replacement.evaluate(()=>{
      self.activationResult=new Promise(resolve=>self.addEventListener('activate',()=>{
        const worker=self.registration.active;
        if(worker?.state==='activated')resolve('activated');
        worker?.addEventListener('statechange',()=>{
          if(worker.state==='activated'||worker.state==='redundant')resolve(worker.state);
        });
      },{once:true}));
    });
    await p.close();
    const result=await replacement.evaluate(()=>Promise.race([
      self.activationResult,new Promise(resolve=>setTimeout(()=>resolve('timeout'),8000))
    ]));
    assert.equal(result,'activated');
    const nextPage=await ctx.newPage();
    // Do not let the harness fall back to a network response for any file.
    server.close();server.closeAllConnections();
    await ctx.setOffline(true);
    await nextPage.goto(url);
    await nextPage.locator('#focus-view').waitFor({state:'attached'});
    await nextPage.waitForFunction(()=>document.querySelector('#value').textContent==='25.6');
    const updated=await revisions(nextPage);
    assert.equal(updated.length,1);assert.notEqual(old[0],updated[0]);
    await nextPage.goto(new URL('/',url).href);
    assert.equal(await nextPage.locator('.home-nav svg').count(),2);
    if(researchUpdate){
      await nextPage.locator('.home-nav a:first-child').click();
      await nextPage.locator('.atlas[data-painted]').waitFor();
      const fingerprint=()=>nextPage.locator('.earth canvas').evaluate(c=>c.toDataURL().slice(-10000));
      const initial=await fingerprint();
      await nextPage.locator('#rotate').press('ArrowRight');
      await nextPage.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
      assert.notEqual(await fingerprint(),initial);
      await nextPage.locator('[aria-label="Mission"]').click();
      await nextPage.locator('.scanner.interactive').waitFor();
      await nextPage.locator('[data-part=cooling]').click();
      await nextPage.locator('[aria-label="Findings"]').click();
      await nextPage.locator('.nominal button').click();
      assert.equal(await nextPage.locator('#pause-value').textContent(),'68.62');
      await nextPage.locator('[aria-label="Ground test"]').click();
      await nextPage.locator('[data-route=separate]').click();
      assert.equal(await nextPage.locator('.rig').getAttribute('data-path'),'separate');
      console.log('New Research page, globe, mesh, values and thermal diagrams available without the server.');
    }
    console.log('Confirmed a waiting update, consistent old version, offline adoption and cache rollover.',old[0].split(':').at(-1),'->',updated[0].split(':').at(-1));
  }finally{server.close();if(browser)await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
