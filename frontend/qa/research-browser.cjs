// Node and the separate Playwright QA installation. No credentials or external link clicks.
const assert=require('node:assert/strict');
const {join}=require('node:path');
const name=process.env.ENGINE||'chromium';
const engine=require('playwright-core')[name];
const phone=name==='webkit';
const root=new URL(process.argv[2]||'http://127.0.0.1:4827/');
if(!['127.0.0.1','cartan.danielwahnich.dev'].includes(root.hostname))throw Error('Unexpected target');
const url=path=>new URL(path,root).href;
const wait=n=>new Promise(resolve=>setTimeout(resolve,n));
(async()=>{
 const b=await engine.launch(phone?{}:{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']});
 try{
  const ctx=await b.newContext({serviceWorkers:'block',isMobile:phone,hasTouch:phone,deviceScaleFactor:phone?2:1,
    viewport:phone?{width:390,height:844}:{width:1440,height:900}});
  const p=await ctx.newPage(), errors=[];
  p.setDefaultTimeout(12000);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('request',r=>{if(/^https?:/.test(r.url())&&new URL(r.url()).origin!==root.origin)errors.push('External request '+r.url())});
  p.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url())});
  await p.addInitScript(()=>{
    window.faults=[];window.samples=0;
    document.addEventListener('securitypolicyviolation',e=>faults.push(e.violatedDirective));
    document.addEventListener('transitionrun',e=>{
      if(e.target.matches('.transfer a, .rail a, header button')&&/color|background/.test(e.propertyName))faults.push(e.propertyName);
    },true);
    const sample=()=>{
      if(getComputedStyle(document.documentElement).getPropertyValue('--ink')&&document.querySelector('.atlas')){
        for(const el of document.querySelectorAll('header a,header button,.lead p,.lead a,.rail a,h1')){
          if(!el.getClientRects().length)continue;
          if(getComputedStyle(el).color!=='rgb(255, 255, 255)')faults.push(el.textContent+' '+getComputedStyle(el).color);
          ++samples;
        }
      }
      if(performance.now()<4000)requestAnimationFrame(sample);
    };
    requestAnimationFrame(sample);
  });
  await p.route('**/research/study.css',async r=>{await wait(380);await r.continue()});
  const at=s=>p.locator(s);
  const choose=selector=>phone?at(selector).tap():at(selector).click();
  const check=async()=>assert.deepEqual(await p.evaluate(()=>faults),[]);
  const checkLayout=async()=>{
    const failures=await p.evaluate(()=>{
      const result=[],width=document.documentElement.clientWidth;
      if(document.documentElement.scrollWidth>width+1)result.push('overflow');
      for(const el of document.querySelectorAll('a,button,summary,h1,h2,h3,.copy p,figure')){
        if(el.matches('.sr *, .skip')||!el.getClientRects().length)continue;
        const r=el.getBoundingClientRect();
        if(r.width<=1)continue;
        if(r.left< -1||r.right>width+1)result.push([el.outerHTML.slice(0,70),r.left,r.right,width]);
        if(el.matches('a,button,summary')&&(r.height<43.8||r.width<43.8))result.push(['size',el.outerHTML.slice(0,48),r.width,r.height]);
        if(el.matches('header a,.rail a,button')&&getComputedStyle(el).backgroundColor!=='rgba(0, 0, 0, 0)')result.push(['backing',el.outerHTML.slice(0,50)]);
      }
      const a=document.querySelector('.lead').getBoundingClientRect(),d=document.querySelector('.earth').getBoundingClientRect();
      if(a.right>d.left&&a.bottom>d.top+1)result.push('copy over planet');
      for(const el of document.querySelectorAll('.rail a,.transfer a'))if(!el.getAttribute('aria-label')&&!el.innerText.trim())result.push('missing control name');
      return result;
    });
    assert.deepEqual(failures,[],JSON.stringify(failures));
  };
  await p.goto(url('/'));await choose('.home-nav a:first-child');
  await p.waitForSelector('.atlas[data-painted]');await wait(1250);
  assert.equal(new URL(p.url()).pathname,'/research/');
  const samples=await p.evaluate(()=>window.samples);
  assert.ok(samples>0);await check();await checkLayout();
  assert.equal(await p.evaluate(()=>document.querySelector('.earth canvas').width**2<=2000000),true);
  const earth=()=>p.evaluate(()=>document.querySelector('.earth canvas').toDataURL().slice(-10000));
  const start=await earth();
  await choose('#rotate');await wait(350);assert.notEqual(await earth(),start);await choose('#rotate');
  await wait(120);const still=await earth();await wait(200);assert.equal(still,await earth());
  await at('#rotate').press('ArrowRight');await wait(100);assert.notEqual(still,await earth());
  // Mobile WebKit's Tab behavior depends on the OS Full Keyboard Access setting.
  if(phone)await at('.rail a:first-child').focus();
  else await at('#rotate').press('Tab');
  assert.equal(await p.evaluate(()=>document.activeElement.matches('.rail a')),true);
  await choose('#film');await p.waitForFunction(()=>document.querySelector('video').readyState>=2);
  await p.keyboard.press('Escape');await p.waitForFunction(()=>!document.querySelector('video').hasAttribute('src'));
  await check();
  console.log(name,'cold film → Research, delayed CSS, white controls, globe rotation, keyboard, film and pause passed.',samples,'samples');
  await p.emulateMedia({reducedMotion:'reduce'});
  await choose('.rail a[href="#mission"]');await at('.scanner.interactive').waitFor();
  for(const part of ['sensor','compute','cooling','']){
    await choose('[data-part="'+part+'"]');
    assert.equal(await at('[data-part="'+part+'"]').getAttribute('aria-pressed'),'true');
  }
  await at('#assembly-model').press('ArrowLeft');await at('#assembly-model').press('Home');
  await choose('.rail a[href="#findings"]');
  for(const [row,n] of [['exchange','60'],['nominal','68.62'],['abort','80'],['bound','89.04']]){
    await choose('.'+row+' button');assert.equal(await at('#pause-value').textContent(),n);
  }
  await at('#eca-2 summary').press('Enter');await at('#eca-2 .detail').waitFor();
  await at('#eca-2 summary').press('Enter');await choose('.advance');
  await choose('.dial:first-child button');assert.match(await at('#temperature-note').textContent(),/2.5 K below/);
  await choose('.dial:last-child button');assert.match(await at('#temperature-note').textContent(),/1.5 K above/);
  await choose('#eca-1 summary');await at('#eca-1 .detail').waitFor();await choose('#eca-1 summary');
  await choose('.rail a[href="#ground-test"]');
  await choose('[data-route=separate]');assert.match(await at('.rig-art').getAttribute('aria-label'),/dedicated/);
  await choose('[data-route=shared]');assert.match(await at('.rig-art').getAttribute('aria-label'),/shared/);
  await choose('.rail a[href="#research-sources"]');await at('#research-sources').waitFor();
  await p.goBack();assert.equal(new URL(p.url()).hash,'#ground-test');
  await p.goForward();assert.equal(new URL(p.url()).hash,'#research-sources');
  await check();
  console.log(name,'component views, four time readings, disclosure keyboard, thermal dials, routes and history passed');
  await p.goto(url('/research/#eca-2'));await p.waitForFunction(()=>Math.abs(document.getElementById('eca-2').getBoundingClientRect().top)<4);
  await choose('#eca-2 .action');await at('#workspace').waitFor();
  assert.equal(new URL(p.url()).search,'?step=commission');
  await at('#card[open]').waitFor();
  await choose('#close');await at('#card').waitFor({state:'hidden'});
  await choose('.transfer a:first-child');await at('.atlas[data-painted]').waitFor();
  await choose('.transfer a:last-child');await at('body[data-ready]').waitFor();
  await choose('[data-go=research]');await at('#research .records').waitFor();
  await choose('.transfer a:first-child');await at('.atlas[data-painted]').waitFor();
  assert.equal(new URL(p.url()).pathname,'/research/');
  await p.unrouteAll({behavior:'wait'});
  for(const [width,height] of [[320,568],[360,740],[375,667],[390,844],[430,932],[667,375],[844,390],[768,1024],[1024,680],[1440,900],[1920,1080]]){
    await p.setViewportSize({width,height});await wait(130);
    await checkLayout();
  }
  await check();
  assert.deepEqual(errors,[]);
  console.log(name,'11 viewports, no overflow, tap bounds, no panel backing, legacy Commission, Notes, destination switch, no runtime CSP errors');
  await ctx.close();
  for(const javaScriptEnabled of [true,false]){
    const q=await b.newPage({javaScriptEnabled,serviceWorkers:'block',reducedMotion:'reduce',viewport:{width:360,height:740}});
    if(javaScriptEnabled)await q.addInitScript(()=>{delete window.WebGL2RenderingContext});
    await q.goto(url('/research/#mission'));
    await q.locator('.assembly-link').waitFor({timeout:4000});
    await q.locator('#eca-2 summary').click();
    assert.equal(await q.locator('#eca-2 .detail').isVisible(),true);
    await q.locator('.rail a[href="#ground-test"]').click();
    assert.equal(new URL(q.url()).hash,'#ground-test');
    await q.close();
  }
  console.log(name,'native article and original fragments passed with WebGL unavailable and with scripting off');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
