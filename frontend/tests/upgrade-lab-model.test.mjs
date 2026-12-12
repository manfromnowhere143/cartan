import assert from 'node:assert/strict';
import test from 'node:test';
import {ANGLES, sceneFrame} from '../upgrade-lab/model.mjs';
test('dimensionless, grayscale geometry remains visible over the orbit',()=>{
 for(const angle of [-150,-70,-39,0,47,125,NaN]) for(const step of ['prepare','exchange','commission','abort']){
   const {faces}=sceneFrame(step,angle);
   assert.ok(faces.length>130 && faces.length<400);
   for(const f of faces){
     assert.ok(f.shade>=28&&f.shade<=240);
     assert.ok(Number.isFinite(f.depth));
     for(const p of f.points.split(' ')){
       const [x,y]=p.split(',').map(Number);
       assert.ok(x>=0&&x<=708&&y>=0&&y<=290);
     }
   }
   assert.ok(faces.every((f,i)=>i===0||faces[i-1].depth<=f.depth));
 }
});
test('turning the camera and moving the cassette change the spatial projection',()=>{
 const base=sceneFrame('prepare',ANGLES.overview);
 assert.notDeepEqual(base,sceneFrame('prepare',ANGLES.bay));
 assert.notDeepEqual(base,sceneFrame('prepare',ANGLES.plan,true));
 assert.notDeepEqual(base,sceneFrame('exchange',ANGLES.overview));
 assert.notDeepEqual(base,sceneFrame('abort',ANGLES.overview));
});
