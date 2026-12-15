// Inspect actual hit regions, selection, keyboard focus, and study continuity.
const {chromium,webkit}=require('playwright-core');
const assert=require('node:assert/strict');
const root=new URL(process.argv[2]);
if(root.hostname!=='127.0.0.1'&&root.origin!=='https://cartan.danielwahnich.dev')throw Error('Unexpected site');
const url=path=>new URL(path,root).href;
const state=el=>({focus:document.activeElement===el,outline:getComputedStyle(el).outlineStyle});
(async()=>{
 for (const [name,engine] of Object.entries({chromium,webkit})){
  const phone=name==='webkit';
  const browser=await engine.launch(phone?{}:{executablePath:process.env.CHROME,args:['--disable-background-networking','--disk-cache-size=1048576']});
  try{
    const p=await browser.newPage({serviceWorkers:'block',reducedMotion:'reduce',
      viewport:phone?{width:390,height:844}:{width:1440,height:875},
      hasTouch:phone,isMobile:phone,deviceScaleFactor:phone?2:1});
    const at=selector=>p.locator(selector);
    const press=selector=>phone?at(selector).tap():at(selector).click();
    const errors=[];p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(12000);
    await p.goto(url('research/#mission'));await at('.scanner.interactive').waitFor();
    for(const id of ['sensor','compute','','cooling']){
      await press('[data-part="'+id+'"]');
      const dest=new URL(await at('.assembly-link').getAttribute('href'),root);
      assert.equal(dest.pathname,'/evolution/');assert.equal(dest.searchParams.get('step'),'3');
      assert.equal(dest.searchParams.get('part'),id||null);
    }
    await press('.assembly-link');
    await at('body[data-ready=true]').waitFor();
    assert.equal(await at('#parts').inputValue(),'cooling');
    await press('#isolate');
    for (const id of ['bus','array','optics','sensor','frame','compute','cooling']){
      await press('#next-part');
      assert.equal(await at('#parts').inputValue(),id);
      assert.equal(new URL(p.url()).searchParams.get('part'),id);
      assert.ok(await at('#split').isDisabled());
      assert.equal(await at('#isolate span').textContent(),'Show all parts');
    }
    await press('#previous-part');
    assert.equal(await at('#parts').inputValue(),'compute');
    await press('#dismiss');
    assert.deepEqual(await at('#parts').evaluate(state),{focus:true,outline:'none'});
    await p.keyboard.press(phone?'Alt+Tab':'Tab');
    assert.deepEqual(await at('#next-part').evaluate(state),{focus:true,outline:'solid'});
    await p.keyboard.press('Enter');await at('#dismiss').press('Enter');
    assert.deepEqual(await at('#parts').evaluate(state),{focus:true,outline:'solid'});
    await at('#names button:visible').first().waitFor();
    assert.equal(await at('#names button:visible').count(),7);
    const label=at('#names button:visible').first();
    await label.focus();await p.waitForFunction(()=>document.querySelectorAll('.leader.active').length===1);
    await label.press('Enter');assert.equal(await at('#parts').inputValue(),'optics');
    await press('#dismiss');
    const sizes=[[320,568],[360,640],[390,844],[440,956],[568,320],[667,375],[844,390],[768,1024],[1024,680],[1440,875]];
    for(const [width,height] of sizes){
      await p.setViewportSize({width,height});
      await p.evaluate(()=>window.scrollTo(0,0));
      await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
      const issues=await p.evaluate(()=>{
        const results=[];
        if(document.documentElement.scrollWidth>innerWidth+1)results.push('overflow');
        for(const el of document.querySelectorAll('.part-walk button,#parts,#split,#names button')){
          const r=el.getBoundingClientRect();
          if(!r.width||getComputedStyle(el).visibility==='hidden')continue;
          if(r.left<-.5||r.right>innerWidth+.5||r.width<43.9||r.height<43.9)results.push([el.id||el.textContent,r.x,r.y,r.width,r.height]);
          if(r.bottom<=innerHeight&&r.top>=0&&!el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)))results.push('blocked '+(el.id||el.textContent));
          if(innerHeight>=568&&r.bottom>innerHeight+1)results.push('below fold '+el.id);
        }
        return results;
      });
      assert.deepEqual(issues,[],name+' '+width+' '+JSON.stringify(issues));
    }
    await p.goto(url('evolution/?view=assembly'));
    await at('body[data-ready=true]').waitFor();
    assert.equal(await at('#parts option[value=sensor]').count(),0);
    await press('#previous-part');assert.equal(await at('#parts').inputValue(),'array');
    await press('#next-part');await press('#next-part');assert.equal(await at('#parts').inputValue(),'frame');
    assert.deepEqual(errors,[]);
    console.log(name,'Research links, seven isolated components, reverse and wrap, phase filter, label focus, pointer and keyboard, ten layout checks passed');
  }finally{await browser.close()}
 }
})().catch(e=>{console.error(e);process.exitCode=1});
