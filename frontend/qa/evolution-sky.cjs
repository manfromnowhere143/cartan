// Offline illustrative sky and atmospheric limb, drawn from seeded noise only.
// No Earth observations, real star positions, geographic data or remote assets.
// Requires @napi-rs/canvas for this optional artwork step, never shipped.
const {createCanvas}=require('@napi-rs/canvas');
const fs=require('node:fs');
const path=require('node:path');
const output=path.join(__dirname,'../evolution');
let seed=938172;
function random(){seed=Math.imul(1664525,seed)+1013904223|0;return (seed>>>0)/4294967296}
const w=2400,h=1500;
const sky=createCanvas(w,h);
const stars=sky.getContext('2d');
for(let i=0;i<1980;i++){
  const x=random()*w,y=random()*h;
  const brightness=random()**6;
  const r=.26+random()*.69+brightness*.51;
  stars.fillStyle='rgba(231,234,240,'+(.11+brightness*.61)+')';
  stars.beginPath();stars.arc(x,y,r,0,Math.PI*2);stars.fill();
  if(brightness>.86){
    const a=stars.createRadialGradient(x,y,0,x,y,6*r);
    a.addColorStop(0,'#ccd7ff33');a.addColorStop(1,'#cadcff00');stars.fillStyle=a;
    stars.fillRect(x-7*r,y-7*r,r*14,r*14);
  }
}
fs.writeFileSync(path.join(output,'orbit-sky.webp'),sky.toBuffer('image/webp',95));

const globe=createCanvas(w,h), ctx=globe.getContext('2d');
const img=ctx.createImageData(w,h);
const field=Float32Array.from({length:256*256},random);
const mix=(a,b,t)=>a+(b-a)*t;
const sat=t=>Math.max(0,Math.min(1,t));
function noise(x,y){
  let i=Math.floor(x),j=Math.floor(y);
  x-=i;y-=j;
  x=x*x*(3-2*x);y=y*y*(3-2*y);
  const a=(i&255),b=(i+1)&255,c=(j&255)*256,d=((j+1)&255)*256;
  return mix(mix(field[a+c],field[b+c],x),mix(field[a+d],field[b+d],x),y);
}
function fbm(x,y,n){
  let f=0,g=.5;
  for(let k=0;k<n;k++){
    f+=noise(x,y)*g;
    const u=1.73*x-1.21*y+6.3;
    y=1.21*x+1.73*y+4.9;x=u;
    g*=.54;
  }
  return f;
}
for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const dx=x-w*1.18,dy=y-h*2.55,R=h*2.03;
  const z=R-Math.sqrt(dx*dx+dy*dy);
  if(z< -350)continue;
  const a=4*(y*w+x);
  const light=Math.exp(-((x/w-.87)**2)/.068);
  const fade=sat((h*.916-y)/(h*.166))*sat((x/w-.24)*2.6);
  const atmosphere=light*(.32*Math.exp(-Math.abs(z)/21)+.2*Math.exp(-Math.abs(z)/87)+.45*Math.exp(-Math.abs(z)/4));
  let v=0,alpha=0;
  if(z<0) { v=210;alpha=atmosphere }
  else{
    const t=R*Math.atan2(dx,-dy)/250, r=Math.sqrt(z*R)*.0049;
    const u=t+fbm(t*1.26,r,5)*.87, j=r+fbm(t,r*1.68+61,5)*.93;
    const band=fbm(u*1.8,j*2.6,9);
    const ice=sat((band-.48)*4.8);
    const albedo=11+ice*82+fbm(j*17,u*9,5)*20;
    v=7+albedo*light*Math.exp(-z/149)*(1+.18*random())+atmosphere*165;
    alpha=.98;
  }
  img.data[a]=v*.93;img.data[a+1]=v*.973;img.data[a+2]=v*1.04;img.data[a+3]=255*fade*alpha;
}
ctx.putImageData(img,0,0);
fs.writeFileSync(path.join(output,'limb.webp'),globe.toBuffer('image/webp',94));
