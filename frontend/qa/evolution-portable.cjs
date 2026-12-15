const {chromium}=require('playwright-core');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const a=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']});
 try{
 const p=await b.newPage({offline:true,reducedMotion:'reduce'});p.setDefaultTimeout(4200);
 const errors=[];p.on('request',r=>{if(r.url().startsWith('http'))errors.push(r.url().slice(0,90))});p.on('pageerror',e=>errors.push(e.message.slice(0,120)));
 p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,140))});
 await p.goto(pathToFileURL(resolve(process.argv[2]||'output/CARTAN-Observatory.html')).href);
 await p.locator('body[data-ready=true]').waitFor();await p.locator('#compare').click();
 await p.locator('#explore').click();await p.locator('#related').click();a.match(p.url(),/study=alignment/);
 await p.locator('#rotation').press('End');a.equal(await p.locator('#value').textContent(),'1.41');
 await p.locator('#film').click();await p.waitForFunction(()=>document.querySelector('video').readyState>=2);await p.keyboard.press('Escape');
 a.deepEqual(errors,[]);console.log('Local file passed offline 3D, comparison, inspection, linked calculation and film');
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,202));process.exitCode=1})
