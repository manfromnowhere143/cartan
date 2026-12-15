// A browser-only loopback tunnel to CARTAN. No certificates or decrypted traffic.
// Deny new connections and close live tunnels before testing a fresh tab.
// This avoids WebKit's automation offline switch, which may reject the navigation
// before the worker is consulted. Prove the cut with an uncached request.
const {webkit}=require('playwright-core');
const {once}=require('node:events');
const assert=require('node:assert/strict');
const httpsProxy=require('node:http').createServer((req,res)=>res.writeHead(403).end());
const net=require('node:net');
const origin='https://cartan.danielwahnich.dev';
const host=new URL(origin).hostname;
let disabled=false,connected=0,rejected=0;
const sockets=new Set();
httpsProxy.on('connect',(req,client,head)=>{
 client.on('error',()=>{});
 if(req.url!==host+':443'||disabled){
  if(disabled)rejected++;
  return client.destroy();
 }
 const upstream=net.connect({host,port:443},()=>{
   if(disabled){upstream.destroy();client.destroy();return}
   connected++;
   client.write('HTTP/1.1 200 Connection Established\r\n\r\n');
   if(head.length)upstream.write(head);
   upstream.pipe(client);client.pipe(upstream);
 });
 upstream.on('error',()=>client.destroy());
 for(const s of [client,upstream]){
   sockets.add(s);s.on('close',()=>sockets.delete(s));
 }
 client.on('close',()=>upstream.destroy());
});
(async()=>{
 httpsProxy.listen(0,'127.0.0.1');await once(httpsProxy,'listening');
 let b;
 try{
  b=await webkit.launch({proxy:{server:'http://127.0.0.1:'+httpsProxy.address().port}});
  const ctx=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:2,reducedMotion:'reduce'});
  ctx.setDefaultTimeout(19000);
  const warm=await ctx.newPage();
  for(const [route,script] of [['/research/','/cartan-sw.js'],['/laboratory/upgrade/','/laboratory/upgrade/sw.js']]){
    await warm.goto(origin+route);
    await warm.waitForFunction(expected=>navigator.serviceWorker.controller?.scriptURL===expected,origin+script);
  }
  assert.ok(connected>0,'Expected WebKit to connect through the temporary CARTAN tunnel');
  const counts=await warm.evaluate(async()=>Promise.all((await caches.keys()).map(async k=>(await (await caches.open(k)).keys()).length)));
  const assets=await warm.evaluate(async()=>{
    const id=(await caches.keys()).find(k=>k.startsWith('cartan-orbit:'));
    return (await (await caches.open(id)).keys()).map(r=>new URL(r.url).pathname);
  });
  for(const asset of ['framing.mjs','entry-wide.webp','entry-compact.webp'])
    assert.ok(assets.includes('/evolution/'+asset));
  assert.deepEqual(counts.sort((a,b)=>a-b),[11,59]);console.log('Public HTTPS WebKit installed both applications',counts);
  disabled=true;
  for(const s of sockets)s.destroy();
  const uncached=await warm.evaluate(()=>fetch('/robots.txt?check=offline',{cache:'no-store'}).then(()=>true,()=>false));
  assert.equal(uncached,false);assert.ok(rejected>0);
  await warm.close();
  console.log('Confirmed loss of network access using an uncached request. Opening a fresh tab.');
  const p=await ctx.newPage();
  const errors=[];p.on('pageerror',err=>errors.push(err.message));
  const visit=async path=>{
   const res=await p.goto(origin+path);
   assert.equal(res.status(),200);
   console.log('Served with network disconnected',path);
  };
  await visit('/evolution/?view=laboratory&study=alignment&angle=90&layout=triangle');
  await p.locator('body[data-ready]').waitFor();
  assert.equal(await p.locator('#value').textContent(),'1.41');
  await visit('/');await p.locator('#hero-title').waitFor();
  await p.locator('.home-nav a:first-child').tap();
  await p.locator('.atlas[data-painted]').waitFor();
  await p.locator('.rail a[href="#mission"]').tap();await p.locator('.scanner.interactive').waitFor();
  await p.locator('[data-part=cooling]').tap();
  await p.locator('.rail a[href="#findings"]').tap();await p.locator('.nominal button').tap();
  assert.equal(await p.locator('#pause-value').textContent(),'68.62');
  console.log('Offline Research navigation, globe, 3D component and original time reading passed');
  await visit('/laboratory/upgrade/?step=abort');
  await p.waitForFunction(()=>document.querySelector('#step-title').textContent.includes('no margin'));
  await p.locator('[data-evidence]').first().tap();
  await p.locator('#card[open]').waitFor();
  assert.equal(await p.locator('#card-title').getAttribute('data-pointer-focus'),'true');
  assert.deepEqual(errors,[]);
  console.log('Passed public WebKit offline reopening and interaction in both scopes with all connections closed');
 }finally{
  await b?.close();for(const s of sockets)s.destroy();httpsProxy.close()
 }
})().catch(e=>{console.error(e);process.exitCode=1});
