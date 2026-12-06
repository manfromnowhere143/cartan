import {projectedFaces,clamp} from './scene-geometry.mjs';

function visiblePart(faces,x,y){
  // Reuse this projection instead of projecting the entire mesh per candidate.
  for(let f=faces.length-1;f>=0;f--){
    const points=faces[f].projected;
    for(let i=1;i<points.length-1;i++){
      const triangle=[points[0],points[i],points[i+1]];
      const signs=triangle.map((a,j)=>{const b=triangle[(j+1)%3];return (b.x-a.x)*(y-a.y)-(b.y-a.y)*(x-a.x);});
      if(signs.every(n=>n<=.001)||signs.every(n=>n>=-.001))return faces[f].part;
    }
  }
  return null;
}

// Drawing-space annotation only. It never supplies physical coordinates.
// A leader is permitted only from a visible face to space outside the silhouette.
export function placeAnnotation(mesh,camera,width,height,part){
  const compact={kind:'compact'};
  if(width<600||height<220)return compact;
  const faces=projectedFaces(mesh,camera,width,height),points=faces.flatMap(f=>f.projected);
  if(!points.length)return compact;
  const bounds={left:Math.min(...points.map(p=>p.x)),right:Math.max(...points.map(p=>p.x)),top:Math.min(...points.map(p=>p.y)),bottom:Math.max(...points.map(p=>p.y))};
  const candidates=faces.filter(f=>f.part===part).map(f=>({x:f.projected.reduce((s,p)=>s+p.x,0)/f.projected.length,y:f.projected.reduce((s,p)=>s+p.y,0)/f.projected.length}))
    .filter(p=>visiblePart(faces,p.x,p.y)===part);
  if(!candidates.length)return compact;
  const labelWidth=204,labelHeight=110,pad=12,gap=24;
  const left=bounds.left>=labelWidth+pad+gap,right=width-bounds.right>=labelWidth+pad+gap;
  if(!left&&!right)return compact;
  const side=right&&(!left||width-bounds.right>=bounds.left)?'right':'left';
  candidates.sort((a,b)=>side==='right'?b.x-a.x:a.x-b.x);
  const point=candidates[0],label={x:side==='right'?width-pad-labelWidth:pad,y:clamp(point.y-36,pad,height-labelHeight-pad),width:labelWidth,height:labelHeight};
  const end={x:side==='right'?label.x-8:label.x+labelWidth+8,y:label.y+22};
  const bend={x:side==='right'?bounds.right+12:bounds.left-12,y:end.y};
  return {kind:'leader',point,label,bend,end,bounds};
}
