// Serial checks against a locally built design preview. Never visit evidence links.
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const base=new URL(process.argv[2]||'http://127.0.0.1:4737/');
if(base.origin!=='http://127.0.0.1:'+base.port)throw Error('A loopback preview is required');

(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME,
    args:['--disable-background-networking','--disk-cache-size=1048576','--disable-component-update']});
  const failures=[];
  try{
    const p=await browser.newPage({viewport:{width:1280,height:800},reducedMotion:'reduce'});
    p.setDefaultTimeout(4500);
    p.on('pageerror',err=>failures.push(err.message));
    p.on('response',r=>{if(r.status()>=400)failures.push(r.status()+' '+r.url())});
    p.on('request',r=>{if(new URL(r.url()).origin!==base.origin)failures.push(r.url())});
    await p.addInitScript(()=>{
      window.calls=0;
      window.unpaintedResizes=0;
      // Setting either canvas dimension clears its bitmap. Once the poster is
      // gone the model must redraw in that same task, before the next paint.
      for(const name of ['width','height']){
        const desc=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,name);
        Object.defineProperty(HTMLCanvasElement.prototype,name,{...desc,set(value){
          desc.set.call(this,value);
          if(this.id!=='model'||document.body.dataset.ready!=='true')return;
          const start=window.calls;
          queueMicrotask(()=>{if(window.calls===start)window.unpaintedResizes++});
        }});
      }
      for(const method of ['drawElements','drawArrays']){
        const original=WebGL2RenderingContext.prototype[method];
        WebGL2RenderingContext.prototype[method]=function(...args){
          window.calls++;
          return original.apply(this,args);
        };
      }
    });
    const at=selector=>p.locator(selector);
    const click=selector=>at(selector).click();
    const read=selector=>at(selector).textContent();
    const paint=()=>p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
    const go=async query=>{
      await p.goto(new URL('/evolution/'+query,base).href);
      await at('body[data-ready],body[data-view=research]').waitFor();
      await paint();
    };
    const ready=()=>at('body').getAttribute('data-ready');
    const inspect=async name=>{
      await paint();
      const problems=await p.evaluate(()=>{
        const invalid=[];
        const width=document.documentElement.clientWidth;
        if(document.documentElement.scrollWidth>width+1)invalid.push('overflow');
        const seen=Array.from(document.querySelectorAll('a,button,input,select,summary')).filter(el=>{
          const r=el.getBoundingClientRect();
          return r.width && r.height && getComputedStyle(el).visibility==='visible' && !el.matches('.skip');
        });
        for(const el of seen){
          const r=el.getBoundingClientRect();
          if(r.left<-2 || r.right>width+2)invalid.push((el.id||el.textContent).trim()+': clipped');
        }
        const overlap=(a,b)=>{
          const A=document.querySelector(a).getBoundingClientRect(),B=document.querySelector(b).getBoundingClientRect();
          if(Math.min(A.right,B.right)-Math.max(A.left,B.left)>1 &&
            Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top)>1)invalid.push(a+' meets '+b);
        };
        overlap('#tools','.count');overlap('#run','#figure-status');overlap('#share','#phases button:last-child');
        overlap('#parts','#part-card');overlap('#choices','#case-body');
        overlap('#choices','#rotation');overlap('#run','.actions');overlap('#compare','#wipe span+span');
        return invalid;
      });
      assert.deepEqual(problems,[],name+' '+problems.join(', '));
    };

    await p.emulateMedia({reducedMotion:'no-preference'});
    await p.goto(base.href);
    await p.waitForFunction(()=>document.querySelector('#hero-video')?.currentTime>0);
    assert.equal(await at('.home-nav a').first().getAttribute('href'),'/research/');
    assert.equal(await at('.home-nav a').last().getAttribute('href'),'/evolution/');
    await click('#motion-toggle');await p.waitForFunction(()=>document.querySelector('#hero-video').paused);
    await click('.home-nav a:last-child');
    await at('body[data-ready=true]').waitFor();
    await click('.brand');await at('#hero-title').waitFor();
    await p.emulateMedia({reducedMotion:'reduce'});
    await p.reload();await at('#hero-title').waitFor();
    assert.equal(await at('#hero-video').getAttribute('src'),null);
    console.log('Passed the film entrance, pause, Laboratory handoff, return and reduced motion');
    await go('');
    assert.equal(await ready(),'true');
    const before=await p.evaluate(()=>window.calls);
    assert.ok(before>0);
    await p.waitForTimeout(320);
    assert.equal(await p.evaluate(()=>window.calls),before);
    await at('#model').press('ArrowRight');await paint();
    assert.ok(await p.evaluate(()=>window.calls)>before);
    await click('#reset');
    await click('#compare');assert.equal(await at('#wipe-position').inputValue(),'31');
    await paint();
    assert.equal(await p.evaluate(()=>window.unpaintedResizes),0,'a resize cleared a displayed WebGL frame');
    await at('#wipe-position').press('End');assert.match(p.url(),/reveal=100/);
    await p.keyboard.press('Escape');assert.equal(await at('#wipe').isVisible(),false);
    await at('#progress').press('Home');assert.equal(await read('#count'),'01');
    await at('#progress').press('ArrowRight');assert.equal(await read('#count'),'02');
    await click('[data-step="3"]');await click('#explore');
    assert.equal(await read('#part-heading'),'Second imager');
    await click('#related');assert.match(p.url(),/study=alignment/);
    await p.goBack();assert.equal(await at('#parts').inputValue(),'sensor');
    await click('#isolate');assert.ok(await at('#split').isDisabled());
    await click('#dismiss');await paint();
    assert.equal(await at('#names button:visible').count(),7);
    await at('#names button').filter({hasText:'Processor'}).click();
    assert.equal(await at('#parts').inputValue(),'compute');
    await at('#parts').selectOption('cooling');assert.equal(await read('#part-heading'),'Heat rejection');
    await at('#split').press('Home');assert.equal(await read('output[for=split]'),'0%');
    await at('#angle').selectOption('profile');await click('#reset');
    assert.equal(await at('#angle').inputValue(),'oblique');
    await click('[data-go=laboratory]');await click('[data-study=time]');assert.equal(await read('#value'),'89.04');
    await click('#choices button:last-child');assert.equal(await read('#value'),'68.62');
    await click('[data-branch=abort]');assert.equal(await read('#value'),'80.00');
    await click('#evidence');assert.ok(await at('#source-dialog').isVisible());
    assert.match(await at('#source-content a').last().getAttribute('href'),/step=abort&mode=nominal/);
    await p.keyboard.press('Escape');
    await click('[data-study=heat]');assert.equal(await read('#value'),'6.108');
    await click('#choices button:nth-child(2)');assert.equal(await read('#value'),'25.6');
    assert.match(await read('#interpretation'),/heavier/);
    await click('[data-study=alignment]');await at('#rotation').press('End');
    assert.equal(await read('#value'),'1.41');assert.match(await read('#bars'),/5 of 6/);
    await click('#choices button:last-child');assert.match(await read('#bars'),/6 of 6/);
    await paint();assert.equal(await at('#alignment-diagram circle').count(),6);
    await p.reload();await at('body[data-ready=true]').waitFor();
    assert.equal(await at('#rotation').inputValue(),'90');assert.match(await read('#bars'),/6 of 6/);
    await click('[data-go=research]');await click('.records details:nth-of-type(3) summary');
    await click('[data-case=heat]');assert.match(p.url(),/study=heat/);
    await p.goBack();assert.equal(await at('#research').isVisible(),true);
    await click('#film');await p.waitForFunction(()=>document.querySelector('video').readyState>=2);
    await p.keyboard.press('Escape');await p.waitForFunction(()=>!document.querySelector('video').hasAttribute('src'));
    console.log('Passed controls, rendering on demand, model selection, lab cases, history and film');

    for(const [width,height] of [[320,568],[390,844],[667,375],[844,390],[768,1024],[1024,680],[1440,900]]){
      await p.setViewportSize({width,height});
      await go('');await inspect(width+' opening');
      await click('#compare');await inspect(width+' comparison');
      await click('nav [data-go=assembly]');await inspect(width+' assembly');
      await at('#parts').selectOption('sensor');await inspect(width+' imager');
      await click('[data-go=laboratory]');await click('[data-study=heat]');await inspect(width+' heat');
      await click('[data-study=alignment]');await inspect(width+' alignment');
      assert.equal(await at('#alignment-diagram circle').first().isVisible(),true);
      await click('[data-go=research]');await inspect(width+' research');
      console.log('Layout passed at '+width+' × '+height);
    }
    await go('');await paint();
    const lost=await p.evaluate(()=>{
      const gl=document.querySelector('#model').getContext('webgl2');
      const ext=gl.getExtension('WEBGL_lose_context');
      if(ext)ext.loseContext();
      return !!ext;
    });
    if(lost){
      await at('body[data-ready=false]').waitFor();
      await click('#retry');await at('body[data-ready=true]').waitFor();
      console.log('Passed context loss and retry');
    }
    await p.addInitScript(()=>{
      const get=HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext=function(kind,...args){
        return kind.startsWith('webgl')?null:get.call(this,kind,...args);
      };
    });
    await go('?step=2');assert.equal(await ready(),'false');
    assert.match(await at('#poster').getAttribute('src'),/orbit-2\.webp/);
    await click('#compare');assert.ok(await at('#original').isVisible());
    await click('[data-step="3"]');assert.match(await at('#poster').getAttribute('src'),/orbit-3\.webp/);
    await click('#explore');assert.equal(await at('#parts').inputValue(),'sensor');
    await click('[data-go=laboratory]');await click('[data-study=alignment]');
    await at('#rotation').press('Home');assert.equal(await read('#value'),'0.00');
    assert.ok(await at('#alignment-diagram circle').first().isVisible());
    await at('#rotation').press('End');assert.equal(await read('#value'),'1.41');
    assert.deepEqual(failures,[]);
    console.log('Passed static comparisons and live 2D reference diagram without WebGL. No page errors or third-party requests.');
  }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
