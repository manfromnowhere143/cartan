// Count commands actually submitted by the local WebGL2 study, including the
// depth pass. Never infer hardware time or power from requestAnimationFrame.
const pw=require('playwright-core'), assert=require('node:assert/strict');
const root=new URL(process.argv[2]);
assert.ok(root.hostname==='127.0.0.1'||root.origin==='https://cartan.danielwahnich.dev');
(async()=>{
for(const e of ['chromium','webkit']){
 const b=await pw[e].launch(e==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']}:{});
 try{
 const p=await b.newPage({serviceWorkers:'block',reducedMotion:'reduce',viewport:{width:1440,height:875}});
 p.setDefaultTimeout(13000);
 const errors=[];p.on('pageerror',err=>errors.push(err.message));
 await p.addInitScript(()=>{
   const api=WebGL2RenderingContext.prototype;
   let fb=null;
   const stats=window.counts={calls:0,offscreen:0,triangles:0,bytes:0};
   for(const key of ['bindFramebuffer','bufferData','drawElements','drawArrays']){
    const fn=api[key];
    api[key]=function(...args){
     if(this.canvas.id==='model'){
      if(key==='bindFramebuffer'){if(args[0]!==this.READ_FRAMEBUFFER)fb=args[1]}
      else if(key==='bufferData'){stats.bytes+=args[1]?.byteLength||0}
      else {stats.calls++;if(fb)stats.offscreen++;
       if(args[0]===this.TRIANGLES)stats.triangles+=args[key==='drawElements'?1:2]/3}
     }
     return fn.apply(this,args);
    }
   }
 });
 await p.goto(new URL('evolution/?view=assembly&step=3',root).href);
 await p.locator('body[data-ready=true]').waitFor();
 const frames=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))));
 await frames();
 const snap=()=>p.evaluate(()=>({...counts})),diff=async(before)=>{
   const now=await snap();return Object.fromEntries(Object.keys(now).map(k=>[k,now[k]-before[k]]))
 };
 const start=await snap();await p.waitForTimeout(180);const idle=await diff(start);
 const act=async action=>{const before=await snap();await action();await frames();return diff(before)};
 const rotate=()=>p.locator('#model').press('ArrowRight');
 const orbit=await act(rotate);
 const zoom=await act(()=>p.locator('#model').press('='));
 const move=await act(()=>p.locator('#split').press('ArrowLeft'));
 const select=await act(()=>p.locator('#parts').selectOption('cooling'));
 const isolate=await act(()=>p.locator('#isolate').click());
 const inspect=await act(rotate);
 await p.locator('[data-go=evolution]').click();await frames();
 await p.locator('#compare').click();await frames();
 const compare=await act(()=>p.locator('#wipe-position').press('ArrowLeft'));
 await p.locator('[data-go=laboratory]').click();await p.locator('[data-study=alignment]').click();await frames();
 const align=await act(()=>p.locator('#rotation').press('ArrowLeft'));
 console.log(JSON.stringify({engine:e,start,idle,orbit,zoom,move,select,isolate,inspect,compare,align}));
 assert.deepEqual(errors,[]);assert.ok(start.calls>0&&start.bytes>0&&idle.calls===0);
 if(!process.env.BASELINE){
   for(const x of [orbit,zoom,inspect])assert.ok(x.calls>0&&x.offscreen===0);
   for(const x of [move,isolate,align])assert.ok(x.offscreen>0);
 }
 }finally{await b.close()}
}
})().catch(e=>{console.error(e);process.exitCode=1});
