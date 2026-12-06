// Real application handlers in jsdom. Does not claim native browser layout.
import test from 'node:test';
import assert from 'node:assert/strict';
import {fixture} from './interior-dom-fixture.mjs';
const q=(f,s)=>f.d.querySelector(s),click=(f,s)=>f.click(q(f,s));
const wait=()=>new Promise(r=>setTimeout(r,40));
test('the exact reported View URL keeps the object outside any modal',async()=>{
 const f=await fixture({url:'/laboratory/?part=support&panel=view&camera=profile&layout=separated&render=drawing'});
 try{
  assert.equal(q(f,'#workspace-inspector').open,false,'View must not cover or disable the stage');
  assert.equal(q(f,'#view-reading').hidden,false);
  assert.ok(q(f,'#stage-controls').contains(q(f,'.camera-controls')));
  assert.equal(q(f,'#module-scene').hidden,false);assert.ok(!q(f,'#module-scene').closest('[inert]'));
  assert.equal(q(f,'#workspace-view').getAttribute('aria-expanded'),'true');
 }finally{await f.close();}
});
test('View adjusts the persistent object, Done preserves it, and Forward reopens only the strip',async()=>{
 const f=await fixture({url:'/laboratory/?part=retention'});
 try{
  const scene=q(f,'#module-scene'),drawing=q(f,'.module-drawing');click(f,'#workspace-view');
  assert.equal(q(f,'#workspace-inspector').open,false);assert.equal(q(f,'.part-selector').hidden,true);
  assert.equal(f.d.activeElement.dataset.camera,'overview');
  const length=f.w.history.length;
  click(f,'[data-camera="profile"]');click(f,'#diagram-layout');click(f,'#drawing-mode');
  assert.equal(f.w.history.length,length);assert.equal(q(f,'#module-scene'),scene);assert.equal(q(f,'.module-drawing'),drawing);
  click(f,'#workspace-view');await wait();
  assert.equal(q(f,'#view-reading').hidden,true);assert.equal(q(f,'.part-selector').hidden,false);
  assert.equal(f.d.activeElement.id,'workspace-view');assert.match(f.w.location.search,/camera=profile&layout=separated&render=drawing/);
  f.w.history.forward();await wait();assert.equal(q(f,'#view-reading').hidden,false);assert.equal(q(f,'#workspace-inspector').open,false);
  click(f,'.instrument-rail a[href^="/research/"]');assert.equal(f.w.location.pathname,'/research/');assert.equal(q(f,'#view-reading').hidden,true);
 }finally{await f.close();}
});
test('View works across narrow, short, reduced-motion and missing-native-dialog configurations',async()=>{
 for(const options of [{width:320,height:568},{width:390,height:844},{width:844,height:390},{reduced:true},{nativeDialog:false}]){
  const f=await fixture({...options,url:'/laboratory/'});
  try{
   click(f,'#workspace-view');assert.equal(q(f,'#workspace-inspector').open,false);assert.ok(!q(f,'#main').inert);
   click(f,'#theme-toggle');assert.equal(f.d.documentElement.dataset.theme,'dark');
   q(f,'[data-camera="interface"]').focus();f.d.activeElement.dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));await wait();
   assert.equal(q(f,'#view-reading').hidden,true);assert.equal(f.d.activeElement.id,'workspace-view');assert.equal(f.w.scrollY,0);
  }finally{await f.close();}
 }
});
test('returning from part reading restores the View strip without a delayed modal-close reversal',async()=>{
 const f=await fixture({url:'/laboratory/?part=support&panel=view&camera=profile'});
 try{
  click(f,'#scene-annotation');assert.equal(q(f,'#workspace-inspector').open,true);
  click(f,'#inspector-close');await wait();assert.equal(q(f,'#workspace-inspector').open,false);
  q(f,'#workspace-inspector').dispatchEvent(new f.w.Event('close'));await wait();
  assert.equal(q(f,'#view-reading').hidden,false);assert.match(f.w.location.search,/panel=view/);assert.match(f.w.location.search,/camera=profile/);
 }finally{await f.close();}
});
