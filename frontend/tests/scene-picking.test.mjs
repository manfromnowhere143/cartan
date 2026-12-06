import test from 'node:test';
import assert from 'node:assert/strict';
import {sceneMesh,cameraFor,hitPart,projectedFaces} from '../scene-geometry.mjs';
import {pickScenePart} from '../scene-picking.mjs';
test('exact and assisted hits agree with the painted face at mobile and desktop sizes',()=>{
 for(const [width,height]of [[288,180],[358,400],[720,160],[1200,700]])for(const preset of ['overview','interface','profile']){
  const mesh=sceneMesh('separated'),camera=cameraFor({camera:preset});
  for(const face of projectedFaces(mesh,camera,width,height)){
   const x=face.projected.reduce((s,p)=>s+p.x,0)/face.projected.length,y=face.projected.reduce((s,p)=>s+p.y,0)/face.projected.length;
   const expected=hitPart(mesh,camera,width,height,x,y);
   assert.equal(pickScenePart(mesh,camera,width,height,x,y),expected);
   assert.equal(pickScenePart(mesh,camera,width,height,x,y,12),expected,'contact allowance must never override an exact hit');
  }
 }
});
test('touch can reach a nearby visible edge without selecting distant empty space',()=>{
 const mesh=sceneMesh(),camera=cameraFor(),width=288,height=180;
 const faces=projectedFaces(mesh,camera,width,height),left=faces.flatMap(f=>f.projected).reduce((a,b)=>a.x<b.x?a:b);
 const x=left.x-5,y=left.y;
 assert.equal(hitPart(mesh,camera,width,height,x,y),null);
 assert.ok(pickScenePart(mesh,camera,width,height,x,y,12));
 assert.equal(pickScenePart(mesh,camera,width,height,x-20,y,12),null);
 for(const [x,y]of [[0,0],[-1,80],[width+1,80],[80,-1],[80,height+1]])assert.equal(pickScenePart(mesh,camera,width,height,x,y,12),null);
});
test('occluded geometry cannot become a touch target',()=>{
 const mesh=sceneMesh(),camera=cameraFor(),width=288,height=180;
 let occluded=0;
 for(const f of projectedFaces(mesh,camera,width,height)){
  const x=f.projected.reduce((s,p)=>s+p.x,0)/f.projected.length,y=f.projected.reduce((s,p)=>s+p.y,0)/f.projected.length;
  const visible=hitPart(mesh,camera,width,height,x,y);
  if(visible&&visible!==f.part){occluded++;assert.equal(pickScenePart(mesh,camera,width,height,x,y,12),visible);}
 }
 assert.ok(occluded>0);
});
