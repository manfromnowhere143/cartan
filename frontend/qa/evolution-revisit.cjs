// Repeat Daniel's route four times through the active root worker. Ordinary
// navigation only. With no scripting the static spacecraft must be available.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const root=new URL(process.argv[2]);
if(root.hostname!=='127.0.0.1'&&root.origin!=='https://cartan.danielwahnich.dev')throw Error('Unreviewed site');
const url=path=>new URL(path,root).href;
(async()=>{
 for(const [name,engine] of Object.entries({chromium,webkit})){
  const b=await engine.launch(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']}:{});
  try{
   const options={viewport:{width:440,height:956},isMobile:true,hasTouch:true,deviceScaleFactor:2};
   const p=await b.newPage({...options,serviceWorkers:'allow'});p.setDefaultTimeout(24000);
   const errors=[];p.on('pageerror',e=>errors.push(e.message));
   await p.addInitScript(()=>{
    window.flash=[];
    const check=()=>{
      const stage=document.querySelector('#stage'),poster=document.querySelector('#poster'),model=document.querySelector('#model');
      if(stage&&poster&&model){
        const shown=e=>getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden';
        const previous=getComputedStyle(stage,'::before').backgroundImage!=='none';
        if(previous&&stage.dataset.entry!=='compact')flash.push('incorrect angle');
        if(shown(poster))flash.push('initial wide still');
        if(previous&&shown(model))flash.push('overlap');
        if(document.body.dataset.ready==='true'&&!shown(model))flash.push('lost stage');
      }
      if(document.getAnimations().some(a=>a.effect?.pseudoElement==='::view-transition-old(root)'&&a.playState==='running'))flash.push('overlaid document');
      if(performance.now()<15000)requestAnimationFrame(check);
    };requestAnimationFrame(check);
   });
   await p.goto(url('research/'));await p.waitForFunction(()=>!!navigator.serviceWorker.controller);
   for(let i=0;i<4;i++){
     await p.locator('.atlas[data-painted]').waitFor();
     await p.locator('header a[href="/evolution/"]').tap();
     await p.locator('body[data-ready=true]').waitFor();
     await p.waitForTimeout(440);
     assert.deepEqual(await p.evaluate(()=>window.flash),[]);
     assert.equal(await p.evaluate(()=>navigator.serviceWorker.controller?.scriptURL),url('cartan-sw.js'));
     await p.locator('header a[href="/research/"]').tap();
     await p.locator('.atlas[data-painted]').waitFor();
     await p.waitForTimeout(410);
     assert.deepEqual(await p.evaluate(()=>window.flash),[]);
   }
   assert.deepEqual(errors,[]);
   await p.close();
   console.log(name,'four repeated Research ↔ Laboratory visits through the installed root worker passed');
   const still=await b.newPage({...options,javaScriptEnabled:false,serviceWorkers:'block'});
   await still.goto(url('evolution/'));const poster=still.locator('#poster');
   await poster.waitFor({state:'visible',timeout:5500});
   await poster.evaluate(el=>el.decode());assert.ok(await poster.evaluate(el=>el.naturalWidth>500));
   console.log(name,'unscripted fallback passed');
  }finally{await b.close()}
 }
})().catch(e=>{console.error(e);process.exitCode=1});
