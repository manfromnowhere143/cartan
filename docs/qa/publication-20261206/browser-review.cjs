const fs=require('fs'),path=require('path'),{createRequire}=require('module');
const req=createRequire('/Users/danielwahnich/.nvm/versions/node/v20.18.3/lib/node_modules/@mermaid-js/mermaid-cli/package.json');
const out=__dirname,base='http://127.0.0.1:55452',checks=[],errors=[];
function check(name,pass){checks.push({name,pass:!!pass});if(!pass)throw Error(name)}
(async()=>{const browser=await req('puppeteer').launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,timeout:20000});
try{const page=await browser.newPage();page.on('pageerror',e=>errors.push(e.message));page.setDefaultTimeout(15000);page.setDefaultNavigationTimeout(20000);
for(const width of [1440,390]){
 await page.setViewport({width,height:900});await page.goto(base+'/',{waitUntil:'domcontentloaded'});
 check('home controls '+width,await page.$eval('.home-nav',e=>e.querySelectorAll('a').length===2));
 await page.screenshot({path:path.join(out,'home-'+width+'.png')});
 await page.click('.home-nav a[href="/laboratory/"]');await page.waitForSelector('#destination-heading:not([hidden])');
 await page.click('#stage-layout');check('exposed exploded control '+width,new URL(page.url()).searchParams.get('layout')==='separated');
 await page.click('#workspace-view');await page.waitForSelector('#view-reading:not([hidden])');await page.keyboard.press('Escape');
 await page.waitForSelector('#view-reading[hidden]');check('Escape closes View '+width,await page.$eval('#workspace-view',e=>e===document.activeElement));
 await page.click('#part-retention');await page.click('#part-retention');await page.waitForSelector('#workspace-inspector[open]');
 await page.keyboard.press('Escape');await page.waitForSelector('#workspace-inspector:not([open])');check('Escape closes inspector '+width,true);
 await page.screenshot({path:path.join(out,'laboratory-'+width+'.png')});
 check('viewport does not overflow '+width,await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 await page.click('#theme-toggle');check('dark appearance '+width,await page.$eval('html',e=>e.dataset.theme==='dark'));
 await page.click('#theme-toggle');
}
for(const route of ['/research/','/interruption/','/evidence/','/comparison/','/sources/','/vision/']){
 await page.goto(base+route,{waitUntil:'domcontentloaded'});check('direct route '+route,await page.$$eval('.surface:not([hidden])',els=>els.length===1));
 if(route==='/interruption/'){check('verified synthetic possibilities',await page.$eval('#anchor-content',e=>/partial\s*\/\s*locked/.test(e.textContent)));await page.click('#inspector-toggle');await page.waitForSelector('#workspace-inspector[open]');await page.screenshot({path:path.join(out,'synthetic-inspection-390.png')});}
}
for(const width of [320,844]){await page.setViewport({width,height:width===844?390:568});await page.goto(base+'/laboratory/',{waitUntil:'domcontentloaded'});await page.screenshot({path:path.join(out,'laboratory-'+width+'.png')});check('no horizontal overflow '+width,await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));}
await page.setJavaScriptEnabled(false);await page.goto(base+'/research/',{waitUntil:'domcontentloaded'});check('no-JavaScript research content',await page.$eval('.surface:not([hidden])',e=>e.dataset.view==='question'&&e.textContent.length>200));
check('no uncaught browser exceptions',errors.length===0);
const result={browser:await browser.version(),checks,errors,scope:'Local recovered package plus undeployed Escape fix, served with package CSP. Actual headless Chrome at four viewport sizes; not physical handset, AT or performance acceptance.'};fs.writeFileSync(path.join(out,'browser-results.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result));
}finally{await browser.close()}})().catch(e=>{fs.writeFileSync(path.join(out,'browser-failure.json'),JSON.stringify({error:e.stack,checks,errors},null,2));console.error(e.stack);process.exitCode=1});
