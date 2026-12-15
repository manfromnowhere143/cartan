// Inspect per-frame foreground and paint transitions as the real stylesheet arrives.
// Block workers in this cold-load test. Installed paths have a separate rehearsal.
const assert = require('node:assert/strict');
const path = require('node:path');
const root = new URL(process.argv[2] || 'http://127.0.0.1:4741/');
if (root.hostname !== '127.0.0.1' && root.origin !== 'https://cartan.danielwahnich.dev')
  throw Error('Unreviewed origin');
const name = process.env.ENGINE || 'chromium';
const engine = require('playwright-core')[name];
const phone = name === 'webkit';
const delay = n => new Promise(resolve => setTimeout(resolve,n));

(async () => {
  const browser = await engine.launch(phone ? {headless:true} : {
    executablePath:process.env.CHROME, args:['--disable-background-networking','--disk-cache-size=1048576']
  });
  try {
    const p = await browser.newPage({serviceWorkers:'block', reducedMotion:'no-preference',
      viewport:phone ? {width:390,height:844} : {width:1440,height:900},
      isMobile:phone, hasTouch:phone});
    const errors = [];
    p.on('pageerror', e => errors.push(e.message));
    p.setDefaultTimeout(13000);
    // A delay before the stylesheet arrives exposed WebKit's native link color.
    await p.route('**/evolution/study.css',async route => {await delay(380);await route.continue()});
    await p.addInitScript(() => {
      const report = window.paint = {transitions:[], tinted:new Set(), samples:0};
      const selector = '.home-nav a,header a,header button,nav span,#explore,#compare,#case-copy p,'+
        '.intro h1,.intro p,.study-tabs button,#parts,#choices button,#finding,#interpretation,#tools button';
      const label = el => el.id || el.dataset.go || el.innerText?.trim().slice(0,22) || el.tagName;
      document.addEventListener('transitionrun', e => {
        if(e.target.matches(selector) && /color|background/.test(e.propertyName))
          report.transitions.push([label(e.target), e.propertyName, getComputedStyle(e.target)[e.propertyName]]);
      },true);
      function sample() {
        const styled = getComputedStyle(document.documentElement).getPropertyValue('--ink');
        for (const el of document.querySelectorAll(selector)) {
          if(!el.getClientRects().length)continue;
          const style=getComputedStyle(el);
          // Sample computed style during parsing, only score frames with author styles.
          const fg=style.color, bg=style.backgroundColor;
          if(!styled || style.visibility==='hidden')continue;
          for(const value of [fg,bg]){
            const c=value.match(/\d+/g);
            if(c && Math.abs(c[2]-c[0])>22)report.tinted.add(label(el)+' '+value);
          }
          report.samples++;
        }
        if(performance.now()<25000)requestAnimationFrame(sample);
      }
      requestAnimationFrame(sample);
    });
    const shot=async label=>{
      if(process.env.CAPTURE)await p.screenshot({path:path.join(process.env.CAPTURE,name+'-'+label+'.jpg'),
        quality:93,caret:'initial',scale:'css'});
    };
    async function check(label){
      const r=await p.evaluate(()=>({...paint,tinted:[...paint.tinted]}));
      console.log(name,label,'samples',r.samples,'tints',r.tinted.slice(0,6),'color transitions',r.transitions.slice(0,6));
      assert.ok(r.samples>0);assert.deepEqual(r.tinted,[]);assert.deepEqual(r.transitions,[]);
    }
    const at = selector=>p.locator(selector);
    const choose = selector=>phone ? at(selector).tap() : at(selector).click();
    await p.goto(root.href);
    await at('.home-nav a:last-child').hover();
    await delay(250);
    await shot('film');await check('film');
    const surfaces=await p.evaluate(()=>Array.from(document.querySelectorAll('.home-nav a, .header-tools .floating-control'))
      .map(el=>getComputedStyle(el)).map(s=>[s.backgroundImage,s.backgroundColor,s.boxShadow]));
    for(const state of surfaces)assert.deepEqual(state,['none','rgba(0, 0, 0, 0)','none']);
    await choose('.home-nav a:last-child');
    await at('body[data-ready=true]').waitFor();
    await delay(450);
    await shot('orbit');await check('first entry');
    await choose('#compare');
    const query=p.url();
    await choose('#focus-view');
    await at('body.expanded').waitFor();
    assert.equal(await at('header').isVisible(),false);
    assert.equal(await at('#figure-status').isVisible(),true);
    assert.equal(await at('#wipe').isVisible(),true);
    await shot('expanded');
    await p.keyboard.press('Escape');
    assert.equal(await at('header').isVisible(),true);
    assert.equal(p.url(),query);
    assert.equal(await at('#wipe-position').inputValue(),'31');
    await choose('#explore');
    await at('#part-heading').waitFor();
    await at('#angle').selectOption('plan');
    await choose('#focus-view');await choose('#focus-view');
    assert.equal(await at('#angle').inputValue(),'plan');
    assert.equal(await at('#parts').inputValue(),'sensor');
    await choose('nav [data-go=laboratory]');
    await choose('[data-study=heat]');await choose('#choices button:nth-child(2)');
    await delay(430);
    await shot('analysis');
    await choose('#focus-view');await choose('#focus-view');
    assert.equal(await at('#value').textContent(),'25.6');
    await check('heat and framing');
    await p.goto(new URL('/evolution/?view=laboratory&study=alignment',root).href);
    await at('body[data-ready=true]').waitFor();
    await delay(320);await check('cold laboratory link');
    await p.emulateMedia({reducedMotion:'reduce'});
    await at('#focus-view').press('Enter');await p.keyboard.press('Escape');
    assert.equal(await p.evaluate(()=>document.activeElement.id),'focus-view');
    assert.equal(await at('#focus-view').evaluate(el=>getComputedStyle(el).outlineStyle),'solid');
    assert.deepEqual(errors,[]);
    console.log(name,'passed transparent controls, delayed CSS, focus, comparison, camera, analysis and return');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
