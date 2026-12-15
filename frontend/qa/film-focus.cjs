// Actual browser dialog focus. No injected styles or synthetic pointer events.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const root=new URL(process.argv[2]);
if(root.hostname!=='127.0.0.1'&&root.origin!=='https://cartan.danielwahnich.dev')throw Error('Unreviewed origin');
const state=el=>({focused:document.activeElement===el,ring:getComputedStyle(el).outlineStyle,
                 marked:el.dataset.pointerFocus==='true'});
const pointer={focused:true,ring:'none',marked:true};
const keyboard={focused:true,ring:'solid',marked:false};
async function check(browser,name,mobile){
 const p=await browser.newPage({viewport:mobile?{width:390,height:844}:{width:1360,height:820},
   isMobile:mobile,hasTouch:mobile,serviceWorkers:'block',reducedMotion:'reduce'});
 p.setDefaultTimeout(7000);
 const errors=[];
 p.on('pageerror',e=>errors.push(e.message));
 const act=locator=>mobile?locator.tap():locator.click();
 const test=async(route,open,dialog)=>{
  await p.goto(new URL(route,root).href);
  const launch=p.locator(open),x=p.locator(dialog+' form button');
  await launch.waitFor();
  await act(launch);await x.waitFor();
  assert.deepEqual(await x.evaluate(state),pointer,route+' pointer autofocus');
  await p.waitForTimeout(190);
  assert.deepEqual(await x.evaluate(state),pointer,route+' settled pointer autofocus');
  assert.equal(await p.locator('video[data-pointer-focus]').count(),0);
  await p.keyboard.press('ArrowDown');
  assert.deepEqual(await x.evaluate(state),keyboard,route+' switch to keyboard');
  await act(x);await x.waitFor({state:'hidden'});
  assert.equal(await launch.evaluate(el=>el===document.activeElement&&getComputedStyle(el).outlineStyle!=='none'),false);
  await launch.press('Enter');await x.waitFor();
  assert.deepEqual(await x.evaluate(state),keyboard,route+' keyboard opening');
  await p.keyboard.press('Escape');await x.waitFor({state:'hidden'});
  assert.deepEqual(await launch.evaluate(state),keyboard,route+' Escape return');
  await act(launch);await act(x);
  // An unpaired zero-count activation after a tap must get visible focus.
  await launch.evaluate(el=>el.click());await x.waitFor();
  assert.deepEqual(await x.evaluate(state),keyboard,route+' assistive-style activation');
  await p.keyboard.press('Escape');await x.waitFor({state:'hidden'});
  console.log(name,mobile?'touch':'mouse',route,dialog,'passed opening, keyboard change, dismissal, Escape and unpaired activation');
 };
 for(const route of ['research/','evolution/'])await test(route,'#film','#cinema');
 await test('evolution/?view=laboratory','#evidence','#source-dialog');
 await p.goto(new URL('laboratory/upgrade/',root).href);
 await act(p.locator('[data-evidence]').first());await p.locator('#card[open]').waitFor();
 assert.deepEqual(await p.locator('#card-title').evaluate(state),pointer);
 // WebKit on macOS uses Option+Tab to reach buttons with default keyboard preferences.
 await p.keyboard.press(name==='webkit'?'Alt+Tab':'Tab');
 assert.deepEqual(await p.locator('#close').evaluate(state),keyboard);
 await p.keyboard.press('Escape');
 await p.locator('#card').waitFor({state:'hidden'});
 assert.equal(await p.locator('[data-pointer-focus]').count(),0);
 assert.deepEqual(errors,[]);
 console.log(name,mobile?'touch':'mouse','independent upgrade dialog and keyboard handoff passed');
 await p.close();
}
(async()=>{
 for(const [name,engine] of Object.entries({chromium,webkit})){
  const browser=await engine.launch(name==='chromium'?{executablePath:process.env.CHROME,args:['--disable-background-networking']}:{});try{
   for(const mobile of [false,true])await check(browser,name,mobile);
   if(name==='chromium'){
    const p=await browser.newPage({forcedColors:'active',serviceWorkers:'block'});
    await p.goto(new URL('research/',root).href);await p.locator('#film').click();
    assert.equal(await p.locator('#cinema button').evaluate(el=>getComputedStyle(el).outlineStyle),'solid');
    console.log('Chromium forced colors retain the close button indicator');
   }
  }finally{await browser.close()}
 }
})().catch(error=>{console.error(error);process.exitCode=1});
