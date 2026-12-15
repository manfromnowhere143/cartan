// Read back the actual WebGL frame synchronously inside the post-draw callback.
// Round-trip the geometry, then repeat with every light redrawn on every pass.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const root=new URL(process.argv[2]);
assert.equal(root.hostname,'127.0.0.1');
async function sequence(browser,address,force=false){
 const page=await browser.newPage({serviceWorkers:'block',reducedMotion:'reduce'});
 try{
   if(force)await page.route('**/evolution/scene.mjs',async r=>{
    const res=await r.fetch(),source=await res.text();
    const body=source.replaceAll('.autoUpdate=false;','.autoUpdate=true;');
    assert.notEqual(source,body);
    await r.fulfill({response:res,body});
   });
   await page.goto(new URL('/evolution/?view=research',address).href);
   return await page.evaluate(async()=>{
     const {createScene}=await import('/evolution/scene.mjs');
     const canvas=document.createElement('canvas');
     canvas.style.cssText='position:fixed;left:0;top:0;width:720px;height:460px';
     document.body.append(canvas);
     const records={};
     let resolveDraw;
     const scene=createScene(canvas,{project(){
       const gl=canvas.getContext('webgl2');
       const pixels=new Uint8Array(canvas.width*canvas.height*4);
       gl.readPixels(0,0,canvas.width,canvas.height,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
       if(gl.getError()!==gl.NO_ERROR||!pixels.some(v=>v!==0))throw Error('Invalid frame');
       resolveDraw(pixels);
     }});
     const show=async(name,t,split,changes={},move)=>{
       const pixels=await new Promise(resolve=>{
         resolveDraw=resolve;
         if(move)move();
         scene.show({t,split,...changes});
       });
       const digest=await crypto.subtle.digest('SHA-256',pixels);
       records[name]=Array.from(new Uint8Array(digest),c=>c.toString(16).padStart(2,'0')).join('');
     };
     await show('orbit',0,0);await show('slide',.3,0);
     await show('change',.7,0);await show('deploy',1.7,0);
     await show('open',3,1);await show('fold',3,.36);
     await show('turn',3,.36,{},()=>scene.orbit(16,7));
     await show('zoom',3,.36,{},()=>scene.changeZoom(1.11));
     await show('select',3,.36,{selected:'cooling'});
     for(const part of ['cooling','sensor','array','optics','frame','compute','bus']){
       await show(part,3,.36,{selected:part,isolation:true});
     }
     await show('compare',3,0,{compare:42},()=>scene.setCamera('oblique'));
     await show('wipe',3,0,{compare:18});await show('originalOnly',3,0,{compare:100});
     await show('changedUnderWipe',2,0,{compare:100});await show('reveal',2,0,{compare:21});
     await show('full',2,0,{compare:0});await show('reset',0,0);
     await show('tilt',1,0,{alignment:true,angle:90});await show('recover',0,0);
     scene.dispose();canvas.remove();
     return records;
   });
 }finally{await page.close()}
}
(async()=>{
 for(const [name,engine] of Object.entries({chromium,webkit})){
   const b=await engine.launch(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']}:{});
   try{
    const after=await sequence(b,root);
    const reference=process.argv[3]?new URL(process.argv[3]):null;
    if(reference)assert.equal(reference.hostname,'127.0.0.1');
    const before=await sequence(b,reference||root,!reference);
    const differences=Object.keys(after).filter(k=>after[k]!==before[k]);
    console.log(JSON.stringify({engine:name,reference:reference?'original mesh':'always redraw',frames:Object.keys(after).length,differences}));
    assert.equal(after.orbit,after.recover);
    assert.equal(after.orbit,after.reset);
    assert.equal(after.orbit,after.originalOnly);
    assert.ok(new Set(Object.values(after)).size>=20);
    assert.deepEqual(differences,[]);
   }finally{await b.close()}
 }
})().catch(e=>{console.error(e);process.exitCode=1});
