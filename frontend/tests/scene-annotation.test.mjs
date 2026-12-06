import test from 'node:test';
import assert from 'node:assert/strict';
import {placeAnnotation} from '../scene-annotation.mjs';
import {sceneMesh,cameraFor,hitPart} from '../scene-geometry.mjs';
test('leaders identify visible geometry and leave the complete silhouette clear',()=>{
 let count=0;
 for(const layout of ['joined','separated'])for(const camera of ['overview','interface','profile'])for(const part of ['module','retention','isolation','support']){
  const mesh=sceneMesh(layout),c=cameraFor({camera}),p=placeAnnotation(mesh,c,1440,500,part);
  if(p.kind!=='leader')continue;count++;
  assert.equal(hitPart(mesh,c,1440,500,p.point.x,p.point.y),part);
  assert.ok(p.label.x+p.label.width<p.bounds.left||p.label.x>p.bounds.right);
  assert.ok(p.label.x>=0&&p.label.y>=0&&p.label.x+p.label.width<=1440&&p.label.y+p.label.height<=500);
 }
 assert.ok(count>=12,'the available views have useful, visible relationships');
});
test('narrow, short, unknown and unavailable geometry cannot fabricate a leader',()=>{
 const mesh=sceneMesh(),camera=cameraFor();
 for(const [w,h]of [[320,400],[390,500],[844,180]])assert.equal(placeAnnotation(mesh,camera,w,h,'module').kind,'compact');
 assert.equal(placeAnnotation(mesh,camera,1440,500,'thruster').kind,'compact');
 assert.equal(placeAnnotation([],camera,1440,500,'module').kind,'compact');
});
