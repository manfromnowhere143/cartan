// Capture the page's own illustration and CARTAN mark, without browser controls.
const {chromium}=require('playwright-core');
const path=require('node:path');
const origin=new URL(process.argv[2]);
if(origin.hostname!=='127.0.0.1')throw Error('Loopback only');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME,
   args:['--disable-background-networking','--disk-cache-size=1048576']});
 try{
  const page=await browser.newPage({viewport:{width:1200,height:630},reducedMotion:'reduce',serviceWorkers:'block'});
  for(const [route,source,target] of [['research/','.atlas[data-painted]','orbit.jpg'],
                                     ['laboratory/upgrade/','#lab-figure svg','exchange.jpg']]){
   await page.goto(new URL(route,origin).href);
   await page.waitForSelector(source);
   await page.evaluate(async selector=>{
    const figure=document.querySelector(selector);
    const logo=document.createElement('img');
    logo.src='/assets/cartan-home-mark.png';
    await logo.decode();
    document.body.replaceChildren(logo,figure);
    Object.assign(logo.style,{position:'absolute',width:'228px',left:'113px',top:'266px'});
    if(figure.matches('.atlas')){
      figure.querySelector('figcaption').remove();
      Object.assign(figure.style,{position:'fixed',inset:'0 0 0 32%'});
      figure.querySelector('.plate').style.width='800px';
    }else{
      Object.assign(figure.style,{position:'absolute',width:'840px',height:'auto',maxHeight:'none',left:'353px',top:'139px'});
    }
    await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
   },source);
   await page.screenshot({path:path.join(__dirname,'../research-page',target),quality:95,caret:'initial'});
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
