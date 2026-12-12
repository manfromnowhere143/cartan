// Dimensionless exhibit geometry. This drawing is not a flight design or model input.
const FACE_IDS = [[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[0,1,5,4],[3,7,6,2]];
const NORMALS = [[0,0,-1],[0,0,1],[-1,0,0],[1,0,0],[0,-1,0],[0,1,0]];
const LIGHT = [-.35,-.42,.84];
export const ANGLES = Object.freeze({ overview:-39, bay:-70, plan:0 });
export const CAMERA_LIMIT = [-150,125];

function box(x,y,z,w,d,h,tone,style='metal') {
  return {p:[[x,y,z],[x+w,y,z],[x+w,y+d,z],[x,y+d,z],[x,y,z+h],[x+w,y,z+h],
    [x+w,y+d,z+h],[x,y+d,z+h]],tone,style};
}
const HOST = [
  box(-1.18,-.71,0,1.9,1.42,.12,124),box(-1.15,-.71,.83,1.86,1.42,.12,184),
  box(-1.16,-.71,.12,.06,1.42,.71,99),box(-1.10,-.71,.12,1.78,.10,.71,137),
  box(-1.10,.61,.12,1.78,.10,.71,119),box(-.96,-.61,.15,.43,1.22,.61,82),
  ...[-.54,.45].map(y=>box(-.59,y,.17,1.28,.085,.076,177)),
  ...[-.69,.61].map(y=>box(-1.12,y,.95,1.80,.08,.085,201)),
  ...[-.70,-.09,.52].map(x=>box(x,-.63,.96,.034,1.26,.037,105)),
  ...[-.67,-.38,.56].map(y=>box(-.99,y,.96,.37,.042,.035,116)),
  box(-.82,-.24,.98,.72,.47,.065,152),box(-.71,-.18,1.05,.49,.35,.024,196),
  ...[-.61,-.48,-.35].map(x=>box(x,-.14,1.076,.035,.26,.014,131)),
];
const WINGS = [-1,1].flatMap(sign=>{
  const y = (v,d) => sign<0 ? -v-d : v;
  return [box(-.65,y(.71,.29),.43,.16,.29,.08,160),box(-1.20,y(.99,1.10),.42,1.24,1.10,.065,61),
    ...Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>
      box(-1.15+j*.187,y(1.037+i*.167,.141),.487,.16,.141,.007,(i+j)%4===2?84:67,'cell'))).flat(),
    ...[1.00,1.54,2.04].map(v=>box(-1.20,y(v,.028),.48,1.24,.028,.019,127)),
    box(-1.20,y(1,1.08),.48,.032,1.08,.020,117),box(.012,y(1,1.08),.48,.028,1.08,.020,117)];
});
const PADS = [[.18,-.30],[.18,.30]];
function payload(step) {
  const slide={prepare:0,exchange:.97,commission:0,abort:.46}[step]??0;
  const up=step==='exchange'?.075:0;
  const t=(x,y,z,w,d,h,v,s)=>box(x+slide,y,z+up,w,d,h,v,s);
  return [t(.27,-.43,.235,.64,.86,.49,step==='abort'?126:194),
    t(.25,-.43,.20,.65,.86,.06,146),t(.30,-.44,.725,.61,.88,.052,212),
    t(.91,-.46,.19,.077,.92,.59,step==='abort'?142:210),
    t(.99,-.33,.35,.025,.66,.22,step==='abort'?64:111,'inset'),
    ...[-.30,-.18,-.06,.06,.18,.30].map(y=>t(1.016,y,.37,.012,.025,.176,181)),
    ...PADS.map(([z,y])=>t(.996,y,z+.084,.032,.055,.045,238)),
    ...[-.34,-.11,.11,.34].map(y=>t(.37,y,.780,.47,.040,.021,116))];
}

const clamp=(v,l,r)=>Math.max(l,Math.min(r,v));
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
export function sceneFrame(step='prepare', yaw=ANGLES.overview, high=false) {
  const a=clamp(Number.isFinite(yaw)?yaw:ANGLES.overview,...CAMERA_LIMIT)*Math.PI/180;
  const tilt=(high?69:30)*Math.PI/180, s=Math.sin(a),c=Math.cos(a),st=Math.sin(tilt),ct=Math.cos(tilt);
  const eye=[-s*ct,c*ct,st];
  const project=([x,y,z])=>[x*c+y*s,(x*s-y*c)*st+z*ct,dot([x,y,z],eye)];
  const meshes=[...HOST,...WINGS,...payload(step)];
  const pos=meshes.flatMap(m=>m.p.map(project));
  const bound=axis=>[Math.min(...pos.map(p=>p[axis])),Math.max(...pos.map(p=>p[axis]))];
  const [l,r]=bound(0),[b,t]=bound(1);
  const scale=Math.min(615/(r-l),219/(t-b),182);
  const plot=p=>[+(354+(p[0]-(l+r)/2)*scale).toFixed(2),+(153-(p[1]-(b+t)/2)*scale).toFixed(2)];
  const faces=meshes.flatMap(m=>FACE_IDS.flatMap((ids,i)=>{
    if(dot(NORMALS[i],eye)<.00001) return [];
    const vertices=ids.map(j=>project(m.p[j]));
    const depth=vertices.reduce((d,p)=>d+p[2],0)/4;
    const shade=Math.round(clamp(m.tone+51*dot(NORMALS[i],LIGHT),28,240));
    return [{points:vertices.map(p=>plot(p).join(',')).join(' '),shade,depth,style:m.style}];
  })).sort((a,b)=>a.depth-b.depth);
  return {faces};
}

// Identical geometry and attributes for the initial HTML and the live camera.
function faceAttributes({points,shade,style}){
  const shadeHex=shade.toString(16).padStart(2,'0');
  return {points,fill:'#'+shadeHex.repeat(3),...(style==='cell'?{class:'cell'}:{})};
}
export function frameMarkup(){
  return sceneFrame().faces.map(face=>{
    const attributes=Object.entries(faceAttributes(face)).map(([key,value])=>` ${key}="${value}"`).join('');
    return `<polygon${attributes}></polygon>`;
  }).join('');
}

export function connectModel(stage, announce, initialStep='prepare'){
  const view=stage.querySelector('[data-model]');
  const layer=view.querySelector('[data-mesh]');
  const controls=stage.querySelector('[data-view-controls]');
  const label=stage.querySelector('[data-model-view]');
  const buttons=[...controls.querySelectorAll('button')];
  const ns='http://www.w3.org/2000/svg';
  let angle=ANGLES.overview, preset='overview', step=initialStep, pointer=null, pending=0;
  const render=()=>{
    const frag=document.createDocumentFragment();
    for(const face of sceneFrame(step,angle,preset==='plan').faces){
      const polygon=document.createElementNS(ns,'polygon');
      for(const [key,value] of Object.entries(faceAttributes(face)))polygon.setAttribute(key,value);
      frag.append(polygon);
    }
    layer.replaceChildren(frag);
  };
  const schedule=()=>{if(!pending)pending=requestAnimationFrame(()=>{pending=0;render();});};
  function updateControls(){
    label.textContent=preset==='overview'?'ISOMETRIC':preset==='bay'?'BAY DETAIL':preset==='plan'?'PLAN':'FREE ORBIT';
    for(const button of buttons)button.setAttribute('aria-pressed',String(button.dataset.camera===preset));
  }
  function choose(value){
    preset=value;angle=ANGLES[value];updateControls();schedule();
    announce(value==='bay'?'Spacecraft bay view.':value==='plan'?'Spacecraft from above.':'Three-quarter spacecraft view.');
  }
  for(const button of buttons)button.addEventListener('click',()=>choose(button.dataset.camera));
  view.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0)return;pointer={id:e.pointerId,x:e.clientX,angle};
  });
  view.addEventListener('pointermove',e=>{
    if(pointer?.id!==e.pointerId)return;
    const dx=e.clientX-pointer.x;if(Math.abs(dx)<7&&!pointer.active)return;
    if(!pointer.active){pointer.active=true;preset='orbit';view.setPointerCapture(e.pointerId);updateControls();}
    angle=clamp(pointer.angle+dx*.49,...CAMERA_LIMIT);schedule();
  });
  function clear(e){if(pointer?.id===e.pointerId)pointer=null;}
  view.addEventListener('pointerup',clear);view.addEventListener('pointercancel',clear);
  view.addEventListener('lostpointercapture',clear);view.addEventListener('pointerleave',clear);
  if(step!=='prepare'||!layer.childElementCount)render();
  stage.dataset.enhanced='true';controls.hidden=false;
  return {setStep(next){if(step!==next){step=next;schedule();}}};
}
