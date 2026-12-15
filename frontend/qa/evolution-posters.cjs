// Optional offline capture of the concept geometry. No remote inputs.
// Serve the built preview on loopback and pass its URL. The renderer is exactly
// the same as the interactive study. WebP output may vary between graphics stacks.
const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');
const origin = new URL(process.argv[2]);
if (origin.hostname !== '127.0.0.1') throw Error('Use a local preview');

(async () => {
  const browser=await chromium.launch({executablePath:process.env.CHROME,headless:true,
    args:['--disable-background-networking','--disk-cache-size=1048576']});
  try {
    const page=await browser.newPage({viewport:{width:1520,height:1020}});
    // Use the read-only page so no second scene is initialized.
    await page.goto(new URL('/evolution/?view=research',origin).href);
    const images=await page.evaluate(async()=>{
      const {createScene}=await import('/evolution/scene.mjs');
      const canvas=document.createElement('canvas');
      canvas.style.cssText='position:fixed;inset:0;width:1520px;height:1020px';
      document.body.append(canvas);
      const frames=[];
      return await new Promise(resolve=>{
        const scene=createScene(canvas,{project:()=>{
          frames.push(canvas.toDataURL('image/webp',.94).split(',')[1]);
          if(frames.length===4){scene.dispose();resolve(frames)}
          else scene.show({t:frames.length,split:0});
        }});
      });
    });
    images.forEach((img,i)=>fs.writeFileSync(path.join(__dirname,'../evolution/',
      i?'orbit-'+i+'.webp':'orbit.webp'),Buffer.from(img,'base64')));
  } finally {await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
