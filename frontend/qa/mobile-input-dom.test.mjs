// Synthetic Pointer Events with explicit scene dimensions. Not native mobile QA.
import test from 'node:test';
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {readFileSync} from 'node:fs';
import {mountSpatialScene} from '../spatial-scene.mjs';
import {cameraFor,sceneMesh,hitPart} from '../scene-geometry.mjs';
const {JSDOM}=createRequire(import.meta.url)(process.env.CARTAN_JSDOM_MODULE);
function rig(width=288,height=230){
 const dom=new JSDOM('<aside><div id="spatial-viewport"><svg class="module-drawing"></svg></div></aside>',{pretendToBeVisual:true});
 const w=dom.window,d=w.document,root=d.querySelector('aside'),viewport=root.firstElementChild;
 const commits=[],selections=[],captures=new Set(),frames=new Map();let seq=0;
 let state={view:'laboratory',part:'module',render:'drawing'};
 w.matchMedia=q=>Object.assign(new w.EventTarget(),{matches:false,media:q});
 w.requestAnimationFrame=fn=>{frames.set(++seq,fn);return seq;};w.cancelAnimationFrame=id=>frames.delete(id);
 Object.defineProperties(viewport,{clientWidth:{value:width},clientHeight:{value:height}});
 viewport.getBoundingClientRect=()=>({left:16,top:200,width,height,right:16+width,bottom:200+height});
 viewport.setPointerCapture=id=>captures.add(id);viewport.hasPointerCapture=id=>captures.has(id);
 viewport.releasePointerCapture=id=>captures.delete(id);
 const scene=mountSpatialScene({root,window:w,select:part=>selections.push(part),commit:patch=>{commits.push(patch);state={...state,...patch};scene.update(state);}});
 scene.update(state);
 const event=(type,x,y,{id=1,primary=id===1,pointer='touch',target=viewport}={})=>{
  const e=new w.MouseEvent(type,{clientX:x+16,clientY:y+200,button:0,bubbles:true,cancelable:true});
  Object.defineProperties(e,{pointerId:{value:id},pointerType:{value:pointer},isPrimary:{value:primary}});target.dispatchEvent(e);return e;
 };
 return {w,d,root,viewport,scene,commits,selections,captures,frames,event,
  tick:()=>{const pending=[...frames.values()];frames.clear();pending.forEach(fn=>fn(w.performance.now()));},
  close:()=>{scene.dispose();w.close();}};
}
test('a vertical touch drag rotates the object at narrow scene sizes',()=>{
 for(const [width,height]of [[288,180],[358,340],[720,160]]){
  const r=rig(width,height);r.event('pointerdown',100,80);r.event('pointermove',100,130);r.event('pointerup',100,130);
  assert.equal(r.commits.length,1);assert.equal(r.commits[0].az,cameraFor().yaw);assert.equal(r.commits[0].el,cameraFor().pitch+10);
  assert.deepEqual(r.selections,[]);assert.equal(r.captures.size,0);r.close();
 }
});
test('the persistent viewport owns capture before SVG children are redrawn',()=>{
 const r=rig();r.event('pointerdown',100,80,{target:r.root.querySelector('polygon')});
 assert.equal(r.captures.has(1),true);r.event('pointermove',140,110);r.tick();
 assert.equal(r.captures.has(1),true);r.event('pointercancel',140,110);assert.equal(r.captures.size,0);
 assert.deepEqual(r.commits,[]);assert.deepEqual(r.selections,[]);r.close();
});
test('a second contact on or outside the object yields to browser zoom without a commit',()=>{
 for(const outside of [false,true]){
  const r=rig();r.event('pointerdown',100,80);r.event('pointermove',140,90);r.tick();
  r.event('pointerdown',160,90,{id:2,target:outside?r.d.body:r.viewport});
  r.event('pointermove',180,100,{id:2});r.event('pointerup',180,100,{id:2});r.event('pointerup',140,90);
  assert.deepEqual(r.commits,[]);assert.deepEqual(r.selections,[]);assert.equal(r.captures.size,0);r.close();
 }
});
test('many pointer samples produce one preview frame and one final view commit',()=>{
 const r=rig(),before=Number(r.root.dataset.draws);r.event('pointerdown',100,80);
 for(let x=110;x<=150;x+=10)r.event('pointermove',x,100);
 assert.equal(Number(r.root.dataset.draws),before);assert.equal(r.frames.size,1);r.tick();
 assert.equal(Number(r.root.dataset.draws),before+1);r.event('pointerup',160,110);
 assert.equal(r.commits.length,1);assert.equal(r.commits[0].az,Math.round(cameraFor().yaw+60*.35));
 assert.equal(r.commits[0].el,cameraFor().pitch+30*.2);assert.equal(r.frames.size,0);r.close();
});
test('a displaced release without intermediate move events cannot select geometry',()=>{
 const r=rig();let point;
 for(let y=20;y<210&&!point;y+=5)for(let x=20;x<268;x+=5)if(hitPart(sceneMesh(),cameraFor(),288,230,x,y)){point={x,y};break;}
 assert.ok(point);r.event('pointerdown',point.x,point.y+30);r.event('pointerup',point.x,point.y);
 assert.deepEqual(r.selections,[]);r.close();
});
test('touch policy preserves native pinch zoom and only applies to the enhanced scene',()=>{
 const css=readFileSync(new URL('../workspace.css',import.meta.url),'utf8');
 assert.match(css,/data-input="orbit"[^{}]*\.scene-viewport\{[^}]*touch-action:pinch-zoom/);
 assert.doesNotMatch(css,/touch-action:none|user-scalable/);
});
test('cancellation, capture loss, resize and route exit cannot commit or leave a pending drag',()=>{
 for(const exit of ['pointercancel','lostpointercapture','resize','blur','route']){
  const r=rig();const initial=r.root.querySelector('svg').innerHTML;
  r.event('pointerdown',100,80);r.event('pointermove',140,110);r.tick();
  if(exit==='route')r.scene.update({view:'question',part:'module',render:'drawing'});
  else if(['resize','blur'].includes(exit))r.w.dispatchEvent(new r.w.Event(exit));
  else r.event(exit,140,110);
  r.event('pointerup',140,110);r.tick();
  assert.deepEqual(r.commits,[]);assert.deepEqual(r.selections,[]);assert.equal(r.frames.size,0);assert.equal(r.captures.size,0);
  assert.equal(r.root.querySelector('svg').innerHTML,initial);r.close();
 }
});
test('a small finger tremor remains one tap, with no camera change or idle frame',()=>{
 const r=rig();let point;
 for(let y=80;y<150&&!point;y+=5)for(let x=80;x<220;x+=5){
  const a=hitPart(sceneMesh(),cameraFor(),288,230,x,y),b=hitPart(sceneMesh(),cameraFor(),288,230,x+2,y+2);
  if(a&&a===b){point={x,y,part:a};break;}
 }
 assert.ok(point);r.event('pointerdown',point.x,point.y);r.event('pointermove',point.x+2,point.y+2);r.event('pointerup',point.x+2,point.y+2);
 assert.deepEqual(r.selections,[point.part]);assert.deepEqual(r.commits,[]);assert.equal(r.frames.size,0);r.close();
});
