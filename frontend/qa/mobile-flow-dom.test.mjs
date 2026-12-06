// Actual app handlers, synthetic touch and explicitly supplied scene dimensions.
// No claim of native gestures, CSS layout or screen-reader/device testing.
import test from 'node:test';
import assert from 'node:assert/strict';
import {fixture} from './interior-dom-fixture.mjs';
import {sceneMesh,cameraFor,hitPart,projectedFaces} from '../scene-geometry.mjs';
const wait=()=>new Promise(r=>setTimeout(r,40));
const q=(f,s)=>{const node=f.d.querySelector(s);assert.ok(node,s);return node;};
const tap=(f,s)=>f.click(q(f,s),{touch:true});
const params=f=>new URLSearchParams(f.w.location.search);
function event(f,type,x,y){
 const e=new f.w.MouseEvent(type,{clientX:x+16,clientY:y+160,button:0,bubbles:true,cancelable:true});
 Object.defineProperties(e,{pointerId:{value:1},pointerType:{value:'touch'},isPrimary:{value:true}});
 q(f,'#spatial-viewport').dispatchEvent(e);
}
test('touch selection → annotation → interface → interrupted state → evidence → return preserves the scene',async()=>{
 for(const options of [
  {width:320,height:568,sceneSize:[288,180]},
  {width:390,height:844,sceneSize:[358,400],reduced:true},
  {width:844,height:390,sceneSize:[720,160],saveData:true},
  {width:390,height:844,sceneSize:[358,400],forced:true,nativeDialog:false},
 ]){
  const f=await fixture({...options,url:'/laboratory/?render=drawing'});
  try{
   const scene=q(f,'#module-scene'),viewport=q(f,'#spatial-viewport'),[width,height]=options.sceneSize;
   assert.equal(q(f,'.module-drawing').getAttribute('viewBox'),`0 0 ${width} ${height}`);
   const mesh=sceneMesh(),camera=cameraFor(),face=projectedFaces(mesh,camera,width,height).find(face=>{
    if(face.part!=='retention')return false;
    const x=face.projected.reduce((s,p)=>s+p.x,0)/face.projected.length,y=face.projected.reduce((s,p)=>s+p.y,0)/face.projected.length;
    return hitPart(mesh,camera,width,height,x,y)==='retention';
   });assert.ok(face);
   const x=face.projected.reduce((s,p)=>s+p.x,0)/face.projected.length,y=face.projected.reduce((s,p)=>s+p.y,0)/face.projected.length;
   event(f,'pointerdown',x,y);event(f,'pointerup',x,y);
   assert.equal(params(f).get('part'),'retention');assert.equal(q(f,'#scene-annotation').hidden,false);assert.equal(q(f,'#workspace-inspector').open,false);
   event(f,'pointerdown',x,y);event(f,'pointerup',x,y);assert.equal(q(f,'#workspace-inspector').open,true);
   tap(f,'#inspector-close');await wait();assert.equal(f.d.activeElement.id,'spatial-viewport');
   tap(f,'#scene-annotation');tap(f,'#interface-open');tap(f,'#inspect-transfer');await wait();
   assert.match(q(f,'#anchor-content').textContent,/partial\s*\/\s*locked/);assert.match(q(f,'#anchor-content').textContent,/unverified/);
   tap(f,'#anchor-next');await wait();assert.equal(f.w.location.pathname,'/evidence/');assert.match(q(f,'#anchor-content').textContent,/Exact fixture bytes verified/);
   f.w.history.back();await wait();f.w.history.back();await wait();tap(f,'#inspector-close');await wait();tap(f,'#inspector-close');await wait();
   assert.equal(f.w.location.pathname,'/laboratory/');assert.equal(params(f).get('part'),'retention');assert.equal(params(f).get('panel'),null);
   assert.equal(q(f,'#module-scene'),scene);assert.equal(q(f,'#spatial-viewport'),viewport);assert.equal(f.w.scrollY,0);
  }finally{await f.close();}
 }
});
test('all interior destinations offer native touch actions and nonmodal rotation with return',async()=>{
 const f=await fixture({width:320,height:568,sceneSize:[288,180],url:'/laboratory/'});
 try{
  const scene=q(f,'#module-scene');
  for(const path of ['laboratory','research','interruption','evidence','comparison','sources','vision']){
   tap(f,`.instrument-rail a[href^="/${path}/"]`);await wait();
   assert.equal(f.w.location.pathname,`/${path}/`);tap(f,'#inspector-toggle');
   assert.equal(q(f,'#workspace-inspector').open,true);tap(f,'#inspector-close');await wait();
   assert.equal(f.d.activeElement.id,'inspector-toggle');
   if(path!=='vision'){
    tap(f,'#workspace-view');const length=f.w.history.length;
    tap(f,'[data-camera="profile"]');tap(f,'[data-orbit="right"]');tap(f,'[data-orbit="down"]');
    assert.equal(params(f).get('az'),'-71');assert.equal(params(f).get('el'),'20');
    assert.equal(f.w.history.length,length);assert.equal(q(f,'#workspace-inspector').open,false);
    tap(f,'#workspace-view');await wait();assert.equal(params(f).get('panel'),null);assert.equal(params(f).get('az'),'-71');
    assert.equal(f.d.activeElement.id,'workspace-view');
   }
   assert.equal(q(f,'#module-scene'),scene);assert.equal(f.w.scrollY,0);
  }
  tap(f,'.instrument-rail a[href="/"]');assert.equal(f.w.location.pathname,'/');
  tap(f,'.home-nav a[href="/laboratory/"]');await wait();assert.equal(f.w.location.pathname,'/laboratory/');assert.equal(f.w.scrollY,0);
 }finally{await f.close();}
});
