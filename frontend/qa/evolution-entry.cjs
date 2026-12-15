// Render the actual page twice with the first scene import held at the network
// boundary. Compare the SAME screen region before and after the renderer draws.
// This site uses system fonts. In WebKit, document.fonts.ready waits on
// the intentionally held module. Never let that wait release the test gate.
process.env.PW_TEST_SCREENSHOT_NO_FONTS_READY='1';
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const root=new URL(process.argv[2]);
if(root.hostname!=='127.0.0.1'&&root.origin!=='https://cartan.danielwahnich.dev')throw Error('Unexpected target');
const profile=process.env.QUICK?[[440,956,2],[1440,900,1]]:
  [[440,956,2],[390,844,2],[320,568,1],[844,390,1],[768,1024,1],[1440,900,1],[1728,886,1]];
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function measure(host,engine,width,height,dpr){
 const mobile=width<600||height<500;
 const p=await host.newPage({viewport:{width,height},deviceScaleFactor:dpr,isMobile:mobile,hasTouch:mobile,
   reducedMotion:width===320?'reduce':'no-preference',serviceWorkers:'block'});
 p.setDefaultTimeout(15500);
 const errors=[];
 p.on('pageerror',err=>errors.push(err.message));
 let release;
 const pause=new Promise(r=>release=r);
 await p.route('**/evolution/scene.mjs',async route=>{await pause;await route.continue()});
 await p.addInitScript(()=>{
  if(location.pathname!=='/evolution/')return;
  window.layers=[];
  addEventListener('pagereveal',e=>window.transition=!!e.viewTransition);
  const observe=()=>{
   const stage=document.querySelector('#stage'),poster=document.querySelector('#poster'),model=document.querySelector('#model');
   if(stage&&model&&poster){
    const visible=el=>{
     const c=getComputedStyle(el);
     return c.display!=='none'&&c.visibility==='visible'&&+c.opacity>.01;
    };
    const bg=getComputedStyle(stage,'::before').backgroundImage!=='none';
    const root=getComputedStyle(document.documentElement,'::view-transition-old(root)');
    const blending=document.getAnimations().some(a=>a.effect?.pseudoElement==='::view-transition-old(root)'&&a.playState==='running');
    layers.push({entry:bg||visible(poster),live:visible(model),state:document.body.dataset.ready,
       overlap:blending&&+root.opacity>.01,pose:stage.dataset.entry});
   }
   if(performance.now()<20000)requestAnimationFrame(observe);
  };requestAnimationFrame(observe);
 });
 try{
  await p.goto(new URL('research/',root).href,{waitUntil:'domcontentloaded'});
  const go=p.locator('header .transfer a[href="/evolution/"]');
  if(mobile)await go.tap();else await go.click();
  await p.waitForURL('**/evolution/',{waitUntil:'domcontentloaded'});
  await p.waitForSelector('#stage');
  await p.waitForFunction(()=>document.querySelector('#ticks i'));
  await p.evaluate(async()=>{
   const bg=getComputedStyle(document.querySelector('#stage'),'::before').backgroundImage;
   if(bg==='none')return document.querySelector('#poster').decode();
   const img=new Image();img.src=bg.match(/^url\(["']?([^"')]+)/)[1];await img.decode();
  });
  await wait(490);
  const region=()=>p.locator('#stage').boundingBox();
  const shot=()=>p.screenshot({scale:'css',caret:'initial',type:'png'});
  const r=await region(),pre=await shot();
  release();await p.waitForSelector('body[data-ready=true]');await wait(430);
  const post=await shot();
  assert.deepEqual(await region(),r);
  const observed=await p.evaluate(()=>{
   const rows=window.layers,start=rows.findIndex(x=>x.entry),active=rows.slice(start);
   return {both:rows.filter(x=>x.entry&&x.live).length,
     gap:active.filter(x=>!x.entry&&!x.live).length,overlap:rows.some(x=>x.overlap),
     still:rows.find(x=>x.entry)?.pose||'legacy',model:rows.at(-1).live,
     held:rows.some(x=>x.entry&&!x.state),viewTransition:!!window.transition};
  });
  if(process.env.CAPTURE&&[440,1440].includes(width)){
   for(const [name,data] of [['preview',pre],['live',post]])
     fs.writeFileSync(path.join(process.env.CAPTURE,engine+'-'+width+'-'+name+'.png'),data);
  }
  // Decode in a separate empty page so the product CSP is left intact.
  const analyzer=await host.newPage();
  const result=await analyzer.evaluate(async({pre,post,r,width,height})=>{
    const sample=async src=>{
     const img=new Image();img.src='data:image/png;base64,'+src;await img.decode();
     if(img.width!==width||img.height!==height)throw Error('Unexpected screenshot resolution '+img.width+'x'+img.height);
     const surface=document.createElement('canvas');
     surface.width=160;surface.height=112;
     const ctx=surface.getContext('2d');
     ctx.drawImage(img,r.x+r.width*.1,r.y+r.height*.12,r.width*.8,r.height*.76,0,0,160,112);
     return ctx.getImageData(0,0,160,112).data.filter((_,i)=>i%4===1);
    };
    const [a,b]=await Promise.all([sample(pre),sample(post)]);
    const mean=arr=>arr.reduce((n,v)=>n+v,0)/arr.length;
    const ma=mean(a),mb=mean(b);
    let aa=0,bb=0,ab=0,err=0;
    for(let i=0;i<a.length;i++){
      const x=a[i]-ma,y=b[i]-mb;
      aa+=x*x;bb+=y*y;ab+=x*y;err+=Math.abs(a[i]-b[i]);
    }
    return {correlation:+(ab/Math.sqrt(aa*bb)).toFixed(4),meanDelta:+(err/a.length).toFixed(2),
      contrast:+Math.sqrt(aa/a.length).toFixed(1)};
  },{pre:pre.toString('base64'),post:post.toString('base64'),r,width,height});
  await analyzer.close();
  console.log(JSON.stringify({engine,width,height,dpr,...observed,...result}));
  assert.deepEqual(errors,[]);
  if(!process.env.BASELINE){
   assert.ok(observed.held&&observed.model,'Must observe both complete states');
   assert.equal(observed.both,0,'Superimposed layers');
   assert.equal(observed.gap,0,'Empty handoff');
   assert.equal(observed.overlap,false,'Old document still blending');
   assert.ok(result.contrast>14&&result.correlation>.94&&result.meanDelta<7,'Preview differs from the live geometry');
  }
 }finally{release();await p.close()}
}
(async()=>{
 for(const [name,engine] of Object.entries({chromium,webkit})){
  const host=await engine.launch(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']}:{});
  try{for(const [w,h,dpr] of profile)await measure(host,name,w,h,dpr)}finally{await host.close()}
 }
})().catch(e=>{console.error(e);process.exitCode=1});
