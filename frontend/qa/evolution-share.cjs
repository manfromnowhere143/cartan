// Render a 1200x630 social preview from the interactive scene and approved mark.
const {chromium}=require('playwright');
const path=require('node:path');
const origin=new URL(process.argv[2]);
if(origin.hostname!=='127.0.0.1')throw Error('Loopback only');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME,headless:true,
   args:['--disable-background-networking','--disk-cache-size=1048576']});
 try{
   const page=await browser.newPage({viewport:{width:1200,height:630},reducedMotion:'reduce'});
   await page.goto(new URL('/evolution/?step=3',origin).href);
   await page.locator('body[data-ready=true]').waitFor({timeout:5000});
   await page.evaluate(()=>{
     for(const node of document.querySelectorAll('header nav,#film,#base,#tools,#evolution'))node.hidden=true;
     Object.assign(document.querySelector('header').style,{position:'absolute',top:'0',height:'100%',left:'26px'});
     Object.assign(document.querySelector('.brand img').style,{width:'230px'});
     document.querySelector('main').style.height='100vh';
     Object.assign(document.querySelector('#stage').style,{inset:'0 0 0 21%'});
   });
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
   await page.screenshot({path:path.join(__dirname,'../evolution/observatory.jpg'),quality:96});
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
