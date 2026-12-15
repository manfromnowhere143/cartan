// An orthographic illustration, independent of the spacecraft and the studies.
// Surface coordinates are unit vectors. Longitude may change, lighting stays put.
import {coast} from './land.mjs';

const rad = Math.PI/180;
const pitch = 21*rad, roll = -15*rad;
const cp=Math.cos(pitch), sp=Math.sin(pitch), cr=Math.cos(roll), sr=Math.sin(roll);
const clamp=x=>Math.min(1,Math.max(0,x));

function continentPoints(){
  const list=[];
  for(let i=0;i<coast.length;i+=2){
    const lat=((i+.5)/3-90)*rad, r=Math.cos(lat), y=Math.sin(lat);
    const step=360/Math.round(540*r);
    const row=coast[i];
    for(let k=0;k<row.length;k+=2){
      const shift=i%4===0?.5:0;
      for(let j=Math.ceil(row[k]/(10*step)-shift); (j+shift)*step<row[k+1]/10; j++){
        const a=(j+shift)*step*rad;
        list.push(r*Math.sin(a), y, r*Math.cos(a));
      }
    }
  }
  return Float32Array.from(list);
}

// Bake the static lighting only when the display size changes. The halo is
// separate from the opaque globe so the distant halves of the orbits disappear.
function lighting(size){
  const surface=document.createElement('canvas');
  surface.width=surface.height=size;
  const g=surface.getContext('2d');
  const r=size/2;
  const img=g.createImageData(size,size);
  let seed=83;
  for(let v=0;v<size;v++){
    const y=1-(v+.5)/r;
    for(let u=0;u<size;u++){
      const x=(u+.5)/r-1;
      const d=x*x+y*y;
      if(d>1)continue;
      const z=Math.sqrt(1-d);
      const sun=clamp(-.54*x+.82*y-.21*z);
      const edge=1-z, rim=edge**4, day=sun**.64;
      const glow=day*(22+48*rim+95*edge**13) + 6*rim + 46*edge**23;
      seed=1664525*seed+1013904223>>>0;
      const light=glow+(seed/4294967295-.5)*(3+day*8);
      const i=(v*size+u)*4;
      img.data[i]=5+light;img.data[i+1]=7+light*1.045;img.data[i+2]=10+light*1.115;
      img.data[i+3]=255*clamp((1-d)*r/2);
    }
  }
  g.putImageData(img,0,0);
  return surface;
}

export function globe(figure){
  const sphere=figure.querySelector('canvas');
  const g=sphere.getContext('2d');
  if(!g)return;
  const points=continentPoints();
  const button=figure.querySelector('button');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let size=0, base, frame=0, previous=0, angle=22, turn=false, visible=true, drag;
  function draw(){
    const w=sphere.clientWidth;
    if(!w)return;
    const target=Math.min(1400,Math.round(w*Math.min(3,Math.max(2,devicePixelRatio))));
    if(!base||target!==size){
      size=target;
      base=lighting(size);
      sphere.width=sphere.height=size;
    }
    const r=size/2;
    g.setTransform(1,0,0,1,0,0);
    g.clearRect(0,0,size,size);
    g.drawImage(base,0,0);
    g.setTransform(r*cr,-r*sr,-r*sr,-r*cr,r,r);
    g.save();
    g.beginPath();g.arc(0,0,.999,0,2*Math.PI);g.clip();
    // Meridians and parallels are projected from the same sphere as the coast.
    g.strokeStyle='rgba(219,233,255,.19)';g.lineWidth=.88/r;
    g.beginPath();
    function vertex(lat,lon,first){
      const x=Math.cos(lat)*Math.sin(lon), yy=Math.sin(lat), z=Math.cos(lat)*Math.cos(lon);
      const y=cp*yy-sp*z;
      if(!first && z*cp+yy*sp>=0)g.lineTo(x,y);else g.moveTo(x,y);
    }
    for(let lat=-75;lat<=75;lat+=15){
      for(let a=-180;a<=180;a+=2)vertex(lat*rad,a*rad,a===-180);
    }
    for(let lon=0;lon<360;lon+=15){
      for(let a=-90;a<=90;a+=2)vertex(a*rad,(lon-angle)*rad,a===-90);
    }
    g.stroke();
    const c=Math.cos(angle*rad),s=Math.sin(angle*rad);
    g.fillStyle='#f2f7ff';
    const unit=Math.max(.00295,.76/r);
    for(let i=0;i<points.length;i+=3){
      const z0=points[i+2]*c+points[i]*s;
      const z=cp*z0+sp*points[i+1];
      if(z<.012)continue;
      const x=points[i]*c-points[i+2]*s;
      const y=cp*points[i+1]-sp*z0;
      const day=clamp(.47-.56*x+.72*y-.22*z);
      const b=unit*(.64+day*.59)*(.61+.39*z);
      g.globalAlpha=.18+.76*day;
      g.fillRect(x-b,y-b,b*2,b*2);
    }
    g.restore();
    if(!figure.hasAttribute('data-painted'))figure.dataset.painted='';
  }
  function tick(now){
    frame=0;
    if(!visible||document.hidden)return;
    if(turn && previous)angle=(angle+Math.min(80,now-previous)*.006)%360;
    previous=now;
    draw();
    if(turn)queue();
  }
  function queue(){
    if(!frame && visible && !document.hidden)frame=requestAnimationFrame(tick);
  }
  function rotate(on){
    turn=on;previous=0;
    button.setAttribute('aria-pressed',String(turn));
    button.title=turn?'Pause rotation':'Rotate Earth';
    queue();
  }
  button.hidden=false;
  button.addEventListener('click',()=>rotate(!turn));
  button.addEventListener('keydown',event=>{
    if(!['ArrowLeft','ArrowRight'].includes(event.key))return;
    event.preventDefault();
    rotate(false);
    angle+=event.key==='ArrowLeft'?-12:12;
    queue();
  });
  reduced.addEventListener('change',()=>rotate(false));
  sphere.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0||drag)return;
    rotate(false);
    drag={x:e.clientX,start:angle,id:e.pointerId};
    sphere.setPointerCapture(e.pointerId);
  });
  sphere.addEventListener('pointermove',e=>{
    if(e.pointerId!==drag?.id)return;
    angle=drag.start+(drag.x-e.clientX)*140/sphere.clientWidth;
    queue();
  });
  sphere.addEventListener('lostpointercapture',()=>{drag=null});
  document.addEventListener('visibilitychange',()=>{previous=0;queue()});
  if('IntersectionObserver' in window){
    new IntersectionObserver(entries=>{
      visible=entries.at(-1).isIntersecting;
      previous=0;queue();
    }).observe(sphere);
  }
  new ResizeObserver(queue).observe(sphere);
  draw();
}
