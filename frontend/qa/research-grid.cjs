// Compare the same globe at three angles across local packages. Count explicit
// grid trigonometry during a key step and measure the actual canvas difference.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const {PNG}=require('pngjs');
async function visit(browser,origin){
 const base=new URL(origin);assert.equal(base.hostname,'127.0.0.1');
 const page=await browser.newPage({viewport:{width:390,height:844},serviceWorkers:'block',reducedMotion:'reduce'});
 try{
  await page.addInitScript(()=>{
    window.trig=0;
    for(const k of ['sin','cos']){
      const original=Math[k];
      Math[k]=n=>{trig++;return original(n)};
    }
  });
  await page.goto(new URL('research/',base).href);
  await page.locator('.atlas[data-painted]').waitFor();
  await page.waitForTimeout(270);
  return await page.evaluate(async()=>{
    const canvas=document.querySelector('.earth canvas'), g=canvas.getContext('2d');
    const data=[];
    for(let step=0;step<3;step++){
      window.trig=0;
      document.querySelector('#rotate').dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight'}));
      await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
      data.push({trig:window.trig,image:canvas.toDataURL().split(',')[1]});
    }
    return data;
  });
 }finally{await page.close()}
}
(async()=>{
 for(const [name,engine] of Object.entries({chromium,webkit})){
  const b=await engine.launch(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']}:{});
  try{
   const before=await visit(b,process.argv[2]),after=await visit(b,process.argv[3]);
   const unpack=x=>PNG.sync.read(Buffer.from(x.image,'base64')).data;
   const delta=after.map((x,i)=>{
     const left=unpack(before[i]), right=unpack(x);
     assert.equal(left.length,right.length);
     let total=0,peak=0;
     for(let k=0;k<left.length;k++){
       const d=Math.abs(left[k]-right[k]);
       total+=d;peak=Math.max(peak,d);
     }
     return {mean:total/left.length,peak};
   });
   console.log(JSON.stringify({engine:name,before:before.map(x=>x.trig),after:after.map(x=>x.trig),delta}));
   assert.equal(new Set(after.map(x=>x.image)).size,3);
   // Canvas path antialiasing can vary across profiles even on identical input.
   // Require less than 0.01 on a 0–255 channel scale, with no large change.
   assert.ok(delta.every(x=>x.mean<.01&&x.peak<24));
   assert.ok(after.every((x,i)=>x.trig<=52&&x.trig>=50&&x.trig<before[i].trig));
  }finally{await b.close()}
 }
})().catch(e=>{console.error(e);process.exitCode=1});
