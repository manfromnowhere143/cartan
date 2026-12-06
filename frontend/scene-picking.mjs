import {projectedFaces} from './scene-geometry.mjs';

// Pick only painted, frontmost faces. The optional contact allowance changes
// input precision, never the geometry or its physical/scientific meaning.
export function pickScenePart(mesh,camera,width,height,x,y,radius=0){
 if(width<=0||height<=0||x<0||y<0||x>width||y>height)return null;
 const faces=projectedFaces(mesh,camera,width,height).reverse();
 const at=(x,y)=>{
  for(const face of faces){
   const ps=face.projected;
   for(let i=1;i<ps.length-1;i++){
    const tri=[ps[0],ps[i],ps[i+1]],signs=tri.map((a,j)=>{const b=tri[(j+1)%3];return (b.x-a.x)*(y-a.y)-(b.y-a.y)*(x-a.x);});
    if(signs.every(s=>s<=.001)||signs.every(s=>s>=-.001))return face.part;
   }
  }return null;
 };
 const exact=at(x,y);if(exact||radius<=0)return exact;
 // Bounded radial samples query the same visible surface as an exact hit.
 // Ambiguous equally close parts deliberately fall back to the named buttons.
 for(let r=3;r<=Math.min(radius,12);r+=3){
  const parts=new Set();
  for(let i=0;i<16;i++){
   const angle=i*Math.PI/8,px=x+Math.cos(angle)*r,py=y+Math.sin(angle)*r;
   if(px>=0&&py>=0&&px<=width&&py<=height){const part=at(px,py);if(part)parts.add(part);}
  }
  if(parts.size)return parts.size===1?[...parts][0]:null;
 }return null;
}
