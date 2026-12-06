// Executes real handlers; width/height and native dialog focus are modelled.
// No CSS layout, physical touch, screen reader or GPU performance claim.
import test from 'node:test';
import assert from 'node:assert/strict';
import {fixture} from './interior-dom-fixture.mjs';
const wait=()=>new Promise(r=>setTimeout(r,40));
const q=(f,s)=>{const node=f.d.querySelector(s);assert.ok(node,s);return node;};
const click=(f,s)=>f.click(q(f,s));
const params=f=>new URLSearchParams(f.w.location.search);
const routes=[['laboratory','laboratory'],['research','question'],['interruption','interruption'],['evidence','evidence'],['comparison','comparison'],['sources','sources'],['vision','vision']];

test('unavailable vision artwork leaves a readable anchor and a usable exit',async()=>{
 const f=await fixture({url:'/vision/'});
 try{
  q(f,'#anchor-content img').dispatchEvent(new f.w.Event('error'));
  assert.match(q(f,'#anchor-content').textContent,/image unavailable/);
  click(f,'#inspector-toggle');assert.match(q(f,'#inspector-content').textContent,/Maintenance, upgrades/);
  click(f,'#inspector-close');await wait();click(f,'#anchor-next');assert.equal(f.w.location.pathname,'/research/');
 }finally{await f.close();}
});

test('part → annotation → inspector → interface → evidence → Back keeps the stage',async()=>{
 const f=await fixture({url:'/laboratory/?camera=profile&layout=separated&render=drawing'});
 try{
  const scene=q(f,'#module-scene'),viewport=q(f,'#spatial-viewport');
  click(f,'#part-isolation');assert.equal(q(f,'#scene-annotation').hidden,false);assert.match(q(f,'#annotation-fact').textContent,/separate evidence/);
  assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(params(f).get('camera'),'profile');
  click(f,'#part-isolation');assert.equal(params(f).get('panel'),'part');assert.equal(q(f,'#workspace-inspector').open,true);
  assert.equal(f.d.activeElement.id,'inspector-title');assert.ok(q(f,'#inspector-content').contains(q(f,'#part-reading')));
  click(f,'#inspector-close');await wait();assert.equal(f.d.activeElement.id,'part-isolation');
  click(f,'#scene-annotation');click(f,'#interface-open');assert.match(q(f,'#interface-description').textContent,/voltage readback alone/);
  click(f,'#inspect-transfer');await wait();assert.match(q(f,'#anchor-content').textContent,/partial\s*\/\s*locked/);
  assert.match(q(f,'#anchor-content').textContent,/unverified/);click(f,'#anchor-next');await wait();
  assert.match(q(f,'#anchor-content').textContent,/Exact fixture bytes verified/);
  f.w.history.back();await wait();f.w.history.back();await wait();
  assert.equal(f.w.location.pathname,'/laboratory/');assert.equal(params(f).get('panel'),'interface');
  click(f,'#inspector-close');await wait();click(f,'#inspector-close');await wait();
  assert.equal(params(f).get('panel'),null);assert.equal(params(f).get('camera'),'profile');assert.equal(params(f).get('layout'),'separated');
  assert.equal(params(f).get('part'),'isolation');assert.equal(q(f,'#module-scene'),scene);assert.equal(q(f,'#spatial-viewport'),viewport);
  assert.equal(f.d.activeElement.id,'scene-annotation');assert.equal(f.w.scrollY,0);
 }finally{await f.close();}
});

test('every destination has a shared shell, own anchor, reading, and focus return at modelled sizes',async()=>{
 for(const [width,height]of [[1440,900],[390,844],[320,568],[844,390]]){
  const f=await fixture({width,height,url:'/laboratory/?part=support&camera=profile'});
  try{
   const shell=q(f,'.interior-shell'),scene=q(f,'#module-scene');
   for(const [path,view]of routes){
    click(f,`.instrument-rail a[href^="/${path}/"]`);await wait();
    assert.equal(f.d.documentElement.dataset.view,view);assert.equal(shell.dataset.destination,view);
    assert.equal(q(f,'#destination-heading').hidden,false);assert.ok(q(f,'#destination-title').textContent.length>8);
    assert.equal(q(f,'#route-anchor').hidden,view==='laboratory');assert.equal(scene.hidden,view==='vision');
    click(f,'#inspector-toggle');assert.equal(q(f,'#workspace-inspector').open,true);assert.equal(f.d.activeElement.id,'inspector-title');
    assert.ok(q(f,'#inspector-content').textContent.trim().length>100);
    q(f,'#inspector-content').scrollTop=180;
    click(f,'#inspector-close');await wait();assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(f.d.activeElement.id,'inspector-toggle');
    f.w.history.forward();await wait();assert.equal(q(f,'#workspace-inspector').open,true);assert.equal(q(f,'#inspector-content').scrollTop,180);
    click(f,'#inspector-close');await wait();
    assert.equal(q(f,'.interior-shell'),shell);assert.equal(q(f,'#module-scene'),scene);assert.equal(f.w.scrollY,0);
    assert.equal(params(f).get('camera'),'profile');
    const ids=[...f.d.querySelectorAll('[id]')].map(n=>n.id);assert.equal(new Set(ids).size,ids.length);
   }
   click(f,'.instrument-rail a[href="/"]');assert.equal(f.d.documentElement.dataset.view,'home');assert.equal(shell.hidden,true);
  }finally{await f.close();}
 }
});

test('direct panel links close in place without needing a previous history entry',async()=>{
 for(const panel of ['part','interface','reading','view']){
  const f=await fixture({url:`/laboratory/?part=retention&panel=${panel}&camera=interface&layout=separated`});
  try{
   assert.equal(q(f,'#workspace-inspector').open,panel!=='view');assert.equal(f.w.history.length,1);
   f.d.dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));await wait();
   assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(f.w.history.length,1);
   assert.equal(params(f).get('part'),'retention');assert.equal(params(f).get('camera'),'interface');assert.equal(params(f).get('panel'),null);
   assert.ok(!f.d.activeElement.closest('dialog'));
  }finally{await f.close();}
 }
});

test('view controls commit in place; closing preserves the chosen view and returns to its opener',async()=>{
 const f=await fixture({url:'/laboratory/?part=isolation'});
 try{
  click(f,'#workspace-view');const length=f.w.history.length;
  click(f,'[data-camera="interface"]');click(f,'#diagram-layout');click(f,'#drawing-mode');
  assert.equal(f.w.history.length,length,'view adjustments are one inspector interaction');
  click(f,'#workspace-view');await wait();
  assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(params(f).get('camera'),'interface');
  assert.equal(params(f).get('layout'),'separated');assert.equal(params(f).get('render'),'drawing');assert.equal(params(f).get('part'),'isolation');
  assert.equal(f.d.activeElement.id,'workspace-view');
 }finally{await f.close();}
});

test('Escape and immediate reselection converge after an asynchronous history dismissal',async()=>{
 const f=await fixture({url:'/laboratory/'});
 try{
  click(f,'#part-retention');click(f,'#part-retention');
  q(f,'#workspace-inspector').dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));
  // Model an input delivered while the close/back event is still pending.
  click(f,'#part-isolation');click(f,'#part-support');await wait();
  assert.equal(params(f).get('part'),'support');assert.equal(params(f).get('panel'),null);
  assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(q(f,'#scene-annotation').hidden,false);
  assert.match(q(f,'#annotation-name').textContent,/Transfer support/);
  f.d.dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));
  assert.equal(params(f).get('part'),null);assert.equal(q(f,'#scene-annotation').hidden,true);assert.equal(f.d.activeElement.id,'part-support');
 }finally{await f.close();}
});

test('unsupported native modal has inert background, keyboard containment, Escape and return',async()=>{
 const f=await fixture({url:'/laboratory/',nativeDialog:false});
 try{
  click(f,'#part-module');click(f,'#scene-annotation');
  const modal=q(f,'#workspace-inspector');assert.equal(modal.getAttribute('aria-modal'),'true');assert.equal(q(f,'#main').inert,true);
  click(f,'#rail-evidence');assert.equal(f.w.location.pathname,'/laboratory/');assert.equal(f.d.activeElement.id,'inspector-title');
  q(f,'#part-reading .scene-source a').focus();modal.dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));
  assert.equal(f.d.activeElement.id,'inspector-close');
  modal.dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));await wait();
  assert.equal(modal.open,false);assert.equal(q(f,'#main').inert,undefined);assert.equal(f.d.activeElement.id,'scene-annotation');
 }finally{await f.close();}
});

test('missing optional rendering and reduced/forced/low-power policies retain the complete actions',async()=>{
 for(const policy of [{sceneFailure:true},{reduced:true},{forced:true},{saveData:true}]){
  const f=await fixture({...policy,url:'/laboratory/'});
  try{
   click(f,'#part-retention');click(f,'#scene-annotation');click(f,'#interface-open');click(f,'#inspect-transfer');await wait();
   assert.match(q(f,'#anchor-content').textContent,/partial\s*\/\s*locked/);
   click(f,'#anchor-next');await wait();click(f,'#inspector-toggle');assert.match(q(f,'#inspector-content').textContent,/synthetic/i);
   assert.equal(q(f,'#hero-video').hasAttribute('src'),false);
  }finally{await f.close();}
 }
});
