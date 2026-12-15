// Bound contrast over any SDR frame by rendering white under the actual scrim.
// Inspect unshadowed text/icon rectangles before anti-aliasing. No production edits.
const assert = require('node:assert/strict');
const {chromium} = require('playwright-core');
const {PNG} = require('pngjs');
const origin = new URL(process.argv[2] || 'http://127.0.0.1:4741/');
if(origin.hostname!=='127.0.0.1') throw Error('Use the loopback rehearsal');
function linear(channel){
  const v=channel/255;
  return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;
}
function contrast(frame,box){
  let max=0;
  const {x,y,width,height}=box;
  assert.ok(x>=0 && y>=0 && width>0 && height>0 && x+width<=frame.width+1 && y+height<=frame.height+1);
  for(let i=Math.floor(y);i<Math.ceil(y+height);i++)for(let j=Math.floor(x);j<Math.ceil(x+width);j++){
    const k=(i*frame.width+j)*4;
    max=Math.max(max,.2126*linear(frame.data[k])+.7152*linear(frame.data[k+1])+.0722*linear(frame.data[k+2]));
  }
  return 1.05/(max+.05);
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']});
  const report=[];
  try{
    const p=await browser.newPage({serviceWorkers:'block',reducedMotion:'reduce'});
    await p.goto(origin.href);
    await p.locator('#theme-toggle').waitFor();
    await p.evaluate(()=>{
      const el=document.querySelector('.hero-picture');
      el.style.background='#fff';
      for(const child of el.children)child.style.visibility='hidden';
      for(const block of document.querySelectorAll('.hero-lockup,.header-tools'))block.style.opacity=0;
    });
    for(const [width,height] of [[320,568],[360,740],[390,844],[430,932],[667,375],[844,390],[768,1024],[1024,680],[1360,808],[1728,885],[2048,1220]]){
      await p.setViewportSize({width,height});
      const rects=await p.evaluate(()=>{
        const rects=[];
        for(const a of document.querySelectorAll('.home-nav a')){
          const text=document.createRange();
          text.selectNodeContents(a.firstChild);
          rects.push([a.innerText,text.getBoundingClientRect().toJSON(),4.5]);
        }
        for(const svg of document.querySelectorAll('.home-nav svg,.header-tools svg,.home-brand-image')){
          if(svg.getClientRects().length)rects.push([svg.parentElement.id||'graphic',svg.getBoundingClientRect().toJSON(),3]);
        }
        return rects;
      });
      const frame=PNG.sync.read(await p.screenshot({caret:'initial'}));
      const readings=rects.map(([name,rect,limit])=>({name,limit,ratio:Math.floor(100*contrast(frame,rect))/100}));
      console.log(width,height,'text',Math.min(...readings.filter(x=>x.limit>3).map(x=>x.ratio)),
        'graphics',Math.min(...readings.filter(x=>x.limit===3).map(x=>x.ratio)),
        readings.filter(x=>x.ratio<x.limit));
      report.push({width,height,readings});
    }
  }finally{await browser.close()}
  if(process.env.RECEIPT)require('node:fs').writeFileSync(process.env.RECEIPT,JSON.stringify(report,null,2)+'\n');
  assert.ok(report.every(row=>row.readings.every(x=>x.ratio>=x.limit)));
})().catch(e=>{console.error(e);process.exitCode=1});
