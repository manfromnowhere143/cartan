// Static previews of the same two initial camera envelopes as the live scene.
// Capture at 2× using a size on each side of the renderer's compact breakpoint.
const {chromium}=require('playwright-core');
const path=require('node:path');
const fs=require('node:fs');
const origin=new URL(process.argv[2]);
if(origin.hostname!=='127.0.0.1')throw Error('Use a local preview');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME,
  args:['--disable-background-networking','--disk-cache-size=1048576']});
 try{
  const page=await browser.newPage({viewport:{width:1200,height:850},deviceScaleFactor:2,serviceWorkers:'block'});
  await page.goto(new URL('/evolution/?view=research',origin).href);
  // Width / height is the ratio of projected envelope half-extents at unit
  // aspect. Object-fit:contain then follows the same limiting axis as WebGL.
  for(const [pose,width,height] of [['compact',574,385],['wide',820,380]]){
   const data=await page.evaluate(async({width,height})=>{
    const {createScene}=await import('/evolution/scene.mjs');
    const canvas=document.createElement('canvas');
    Object.assign(canvas.style,{width:width+'px',height:height+'px',position:'fixed',top:0,left:0});
    document.body.append(canvas);
    return new Promise((resolve,reject)=>{
     const scene=createScene(canvas,{project(_points,w,h,az,el){
      if(w!==width||h!==height||az!==43||el!==32)reject(Error('Unexpected camera or layout'));
      const image=canvas.toDataURL('image/webp',.96);
      if(!image.startsWith('data:image/webp;'))reject(Error('No WebP encoder'));
      resolve(image.split(',')[1]);
      queueMicrotask(()=>{scene.dispose();canvas.remove()});
     }});
    });
   },{width,height});
   const file=path.join(__dirname,'../evolution/entry-'+pose+'.webp');
   fs.writeFileSync(file,Buffer.from(data,'base64'));
   console.log(pose,width*2,height*2,fs.statSync(file).size);
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
