const assert=require('node:assert/strict');
const {chromium}=require('playwright-core');
const {pathToFileURL}=require('node:url');
const {resolve}=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME,args:['--disk-cache-size=1048576','--disable-background-networking']});
 try{
  const p=await browser.newPage({offline:true,reducedMotion:'reduce',viewport:{width:1360,height:820}});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message.slice(0,166)));
  p.on('request',req=>{if(/^https?:/.test(req.url()))errors.push(req.url().slice(0,142))});
  p.setDefaultTimeout(7200);
  await p.goto(pathToFileURL(resolve(process.argv[2])).href);
  await p.locator('.atlas[data-painted]').waitFor();
  await p.locator('#film').click();
  await p.waitForFunction(()=>document.querySelector('video').readyState>=2);
  await p.keyboard.press('Escape');
  await p.locator('.rail a:first-child').click();
  await p.locator('.scanner.interactive').waitFor();
  await p.locator('[data-part=cooling]').click();
  await p.locator('.rail a[href="#findings"]').click();
  await p.locator('.nominal button').click();
  assert.equal(await p.locator('#pause-value').textContent(),'68.62');
  await p.locator('.rail a[href="#ground-test"]').click();
  await p.locator('[data-route=separate]').click();
  assert.equal(await p.locator('.rig').getAttribute('data-path'),'separate');
  assert.deepEqual(errors,[]);
  console.log('Offline Research HTML passed globe, embedded film, 3D, times and ground comparison without network requests.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message.slice(0,240));process.exitCode=1});
