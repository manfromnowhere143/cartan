// Real application modules in an isolated DOM, not a browser/device rendering test.
// Uses existing local jsdom via CARTAN_JSDOM_MODULE; no production dependency.
import test from 'node:test';
import assert from 'node:assert/strict';
import {fixture} from './interior-dom-fixture.mjs';
test('touch-open and touch-close preserve focus without pointer-outline eligibility',async()=>{
  const f=await fixture({url:'/laboratory/'}),{d,click}=f,open=d.querySelector('#inspector-toggle'),close=d.querySelector('#inspector-close');
  click(open,{touch:true});assert.equal(d.activeElement.id,'inspector-title');assert.equal(d.activeElement.dataset.pointerFocus,'true');
  assert.equal(d.querySelector('#workspace-inspector').open,true);
  click(close,{touch:true});await new Promise(r=>setTimeout(r,35));assert.equal(d.activeElement,open);assert.equal(open.dataset.pointerFocus,'true');assert.equal(d.querySelector('#workspace-inspector').open,false);
  await f.close();
});
test('a typed zero-count touch click does not become keyboard focus',async()=>{
  const f=await fixture({url:'/laboratory/'});f.click(f.d.querySelector('#inspector-toggle'),{touch:true,detail:0});
  assert.equal(f.d.activeElement.id,'inspector-title');assert.equal(f.d.activeElement.dataset.pointerFocus,'true');await f.close();
});
test('a webview zero-count MouseEvent after a completed touch stays pointer-originated',async()=>{
  const f=await fixture({url:'/laboratory/'});f.click(f.d.querySelector('#inspector-toggle'),{detail:0});
  assert.equal(f.d.activeElement.id,'inspector-title');assert.equal(f.d.activeElement.dataset.pointerFocus,'true');
  f.click(f.d.querySelector('#inspector-close'),{detail:0});await new Promise(r=>setTimeout(r,35));assert.equal(f.d.activeElement.dataset.pointerFocus,'true');
  // The prior gesture has been consumed: this subsequent AT click is distinct.
  f.click(f.d.querySelector('#inspector-toggle'),{pointer:false,detail:0});assert.equal(f.d.activeElement.dataset.pointerFocus,undefined);await f.close();
});
test('cancelled gestures do not mask a later assistive activation',async()=>{
  const f=await fixture({url:'/laboratory/'}),{w,d,click}=f,open=d.querySelector('#inspector-toggle');
  open.dispatchEvent(new w.Event('pointerdown',{bubbles:true}));open.dispatchEvent(new w.Event('pointercancel',{bubbles:true}));
  click(open,{pointer:false,detail:0});assert.equal(d.activeElement.dataset.pointerFocus,undefined);await f.close();
});
test('keyboard and assistive opening retain visible-focus eligibility',async()=>{
  for(const assistive of [false,true]){
    const f=await fixture({url:'/laboratory/'}),{w,d,click}=f,open=d.querySelector('#inspector-toggle');
    open.dispatchEvent(new w.Event('pointerdown',{bubbles:true}));open.focus();
    if(!assistive)open.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Enter',bubbles:true}));
    click(open,{pointer:false,detail:0});assert.equal(d.activeElement.id,'inspector-title');assert.equal(d.activeElement.dataset.pointerFocus,undefined);
    assert.equal(d.querySelectorAll('[data-pointer-focus]').length,0);await f.close();
  }
});
test('Safari Option+Tab restores keyboard indication synchronously',async()=>{
  const f=await fixture({url:'/laboratory/'}),{w,d,click}=f;click(d.querySelector('#inspector-toggle'));const close=d.activeElement;
  close.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Alt',bubbles:true}));assert.equal(close.dataset.pointerFocus,'true');
  close.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',altKey:true,bubbles:true}));assert.equal(close.dataset.pointerFocus,undefined);assert.equal(d.activeElement,close);await f.close();
});
test('pointer presentation covers routes, component/evidence controls and restored focus',async()=>{
  const f=await fixture(),{w,d,click}=f;
  click(d.querySelector('.home-nav a[href="/laboratory/"]'));assert.equal(d.querySelector('.surface.active').dataset.view,'laboratory');assert.equal(d.activeElement.id,'destination-title');assert.equal(d.activeElement.dataset.pointerFocus,'true');
  for(const b of d.querySelectorAll('[data-component]')){click(b);assert.equal(d.activeElement,b);assert.equal(b.dataset.pointerFocus,'true');assert.equal(b.getAttribute('aria-pressed'),'true');}
  click(d.querySelector('nav a[href^="/evidence/"]'));
  click(d.querySelector('#inspector-toggle'));
  for(const b of d.querySelectorAll('[data-evidence]')){click(b);assert.equal(d.activeElement,b);assert.equal(b.dataset.pointerFocus,'true');}
  d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true}));assert.equal(d.querySelectorAll('[data-pointer-focus]').length,0);
  // Evidence now loads on entry; let its verified read settle before DOM teardown.
  await new Promise(r=>setTimeout(r,25));await f.close();
});
test('native media controls and text inputs are not subject to pointer-outline suppression',async()=>{
  const f=await fixture(),{w,d}=f;
  const input=d.createElement('input'),video=d.createElement('video');video.controls=true;d.body.append(input,video);
  for(const node of [input,video]){node.dispatchEvent(new w.Event('pointerdown',{bubbles:true}));node.focus();assert.equal(node.dataset.pointerFocus,undefined);}
  await f.close();
});
test('real app selects mobile looping media and resumes temporary navigation suspension',async()=>{
  const f=await fixture(),{d,click}=f,v=d.querySelector('#hero-video');
  assert.match(v.src,/mobile-540p/);assert.equal(v.loop,true);assert.equal(v.muted,true);assert.equal(v.paused,false);
  v.currentTime=7;click(d.querySelector('.home-nav a[href="/laboratory/"]'));assert.equal(v.paused,true);
  click(d.querySelector('.brand'));await Promise.resolve();assert.equal(v.paused,false);assert.equal(v.currentTime,7);
  click(d.querySelector('#motion-toggle'));assert.equal(v.paused,true);
  click(d.querySelector('.home-nav a[href="/laboratory/"]'));click(d.querySelector('.brand'));await Promise.resolve();assert.equal(v.paused,true);await f.close();
});
test('real app respects reduced motion and Save-Data without attaching a source',async()=>{
  for(const policy of [{reduced:true},{saveData:true}]){
    const f=await fixture(policy),v=f.d.querySelector('#hero-video');assert.equal(v.hasAttribute('src'),false);assert.equal(v.paused,true);assert.equal(f.d.querySelector('#motion-toggle').hidden,true);await f.close();
  }
});
