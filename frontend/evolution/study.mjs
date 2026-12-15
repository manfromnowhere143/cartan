import {installFocusPresentation} from '../focus-presentation.mjs';
installFocusPresentation(document);

import { views, decode, encode, chapters, parts, timeCase, compareMass, separation } from './state.mjs';
import data from './results.mjs';
import {compactView} from './framing.mjs';

const $ = s => document.querySelector(s);
const all = s => Array.from(document.querySelectorAll(s));
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const record = file => 'https://github.com/manfromnowhere143/cartan/blob/' + data.revision + '/' + file;
const ui = { body:document.body, run:$('#run'), progress:$('#progress'), split:$('#split'), parts:$('#parts'),
  stage:$('#stage'), labels:$('#names'), lines:$('#leaders'), card:$('#part-card'), video:$('video') };
let s=decode(location.search), model, loading=false, timeline=0, tween=0, playing=false, isolated=false;
let t=s.step, split=s.view==='assembly'?s.split/100:0;
const pad = n => String(n).padStart(2,'0');
const pressed = (el,value) => el.setAttribute('aria-pressed',String(value));

for (const a of all('[data-record]')) a.href=record(a.dataset.record);
for(let i=0;i<=120;i++)$('#ticks').append(document.createElement('i'));
const svgNS='http://www.w3.org/2000/svg';
const pointers={};
for(const [id,[name]] of Object.entries(parts)){
  const btn=document.createElement('button'), path=document.createElementNS(svgNS,'path');
  const group=document.createElementNS(svgNS,'g'), point=document.createElementNS(svgNS,'circle');
  const ring=document.createElementNS(svgNS,'circle');
  group.classList.add('leader');
  group.style.display='none';
  point.setAttribute('r','2.6');ring.setAttribute('r','7');
  group.append(path,ring,point);
  for(const event of ['pointerenter','pointerleave','focus','blur']){
    btn.addEventListener(event,()=>group.classList.toggle('active',btn.matches(':hover,:focus-visible')));
  }
  btn.type='button';btn.textContent=name;btn.hidden=true;
  btn.addEventListener('click',()=>selectPart(id,true));
  ui.labels.append(btn);ui.lines.append(group);pointers[id]={btn,path,point,ring,group};
}

const overlay=document.createElementNS(svgNS,'g');overlay.id='alignment-diagram';
ui.lines.append(overlay);
function referenceDiagram(points) {
  overlay.replaceChildren();
  if(!points?.length)return;
  const [a,b,c,d,e,f]=points;
  function line(from,to,dash=false) {
    const path=document.createElementNS(svgNS,'path');
    path.setAttribute('d','M'+from.join(' ')+' L'+to.join(' '));
    path.setAttribute('stroke','#fff');path.setAttribute('stroke-width','1.35');
    if(dash)path.setAttribute('stroke-dasharray','4 5');
    overlay.append(path);
  }
  function dot([x,y],r,open=false) {
    const pt=document.createElementNS(svgNS,'circle');
    for(const [k,v] of Object.entries({cx:x,cy:y,r,fill:open?'#080a0d':'white',stroke:open?'white':'#080a0d','stroke-width':1.7}))pt.setAttribute(k,v);
    overlay.append(pt);
  }
  line(a,b,true);
  if(s.triangle){line(a,d);line(b,d);line(c,d,true);dot(c,5,true)}
  line(e,f,true);
  dot(e,8,true);dot(f,8);dot(d,5);dot(a,5);dot(b,5);
}
function project(pts,w,h,az,el,zoom,landmarks) {
  referenceDiagram(landmarks);
  // Called immediately after renderer.render(). Only one layer may be visible.
  if(ui.body.dataset.ready!=='true'){
    ui.body.dataset.ready='true';
    delete ui.stage.dataset.entry;
  }
  const isAssembly=s.view==='assembly' && !isolated && !s.selected;
  const phone=innerWidth<=900;
  const annotate=isAssembly && split>.62 && (innerWidth>=740||h>280) && zoom<=1.1 &&
    Math.abs(((az-43)%360+540)%360-180)<8 && Math.abs(el-32)<9;
  // Label coordinates are tied to mesh landmarks. Suppress the layout when it
  // cannot stay readable. The same parts are always available in the selector.
  const seats = phone ?
    {array:[0,.115],sensor:[0,.31],frame:[0,.47],optics:[0,.84],
    cooling:[1,.09],bus:[1,.26],compute:[1,.895]} : {array:[0,.17],sensor:[0,.337],frame:[0,.475],optics:[0,.79],
    cooling:[1,.127],bus:[1,.321],compute:[1,.875]};
  for(const [id,{btn,path,point,ring,group}] of Object.entries(pointers)){
    const place = annotate && pts[id];
    btn.hidden=!place;
    group.style.display=place?'':'none';
    if(!place)continue;
    const [right,fraction]=seats[id], [x,y]=place;
    const name=phone?({array:'Solar',optics:'Optics',compute:'Processor',bus:'Bus',frame:'Frame',sensor:'Imager',cooling:'Cooling'})[id]:parts[id][0];
    if(btn.textContent!==name)btn.textContent=name;
    const dx=phone?(right?w-btn.offsetWidth-23:btn.offsetWidth+23):(right?w*.977:w*.023);
    // Route through the gap above the tube, clear of the second imager.
    const dy=id==='frame'&&pts.sensor ? (pts.sensor[1]+y)/2+.047*Math.min(w,h) : h*fraction;
    const run=Math.min(Math.abs(dx-x)*.7,Math.abs(y-dy)*(id==='compute' ? .52 : .85));
    path.setAttribute('d','M'+x+' '+y+' L'+(x+Math.sign(dx-x)*run)+' '+dy+' H'+dx);
    for(const node of [point,ring]){
      node.setAttribute('cx',x);node.setAttribute('cy',y);
    }
    btn.className=right?'':'left';
    btn.style.left=(dx+(right?10:-10))+'px';
    btn.style.top=dy+'px';
  }
}
// With no graphics context the alignment calculation remains an interactive
// orthographic construction. Unit coordinates are independent of the artwork.
function fallback() {
  if(ui.body.dataset.ready!=='false')return;
  const lab=s.view==='laboratory', diagram=lab&&s.study==='alignment';
  const step=lab?(s.study==='heat'?2:1):s.step;
  const poster=$('#poster');
  poster.hidden=diagram;
  const source='/evolution/orbit'+(step?'-'+step:'')+'.webp';
  if(poster.getAttribute('src')!==source)poster.src=source;
  poster.alt='Concept observatory, '+chapters[step].name.toLowerCase()+'.';
  ui.lines.style.visibility=diagram?'visible':'hidden';
  for(const {group,btn} of Object.values(pointers)){group.style.display='none';btn.hidden=true}
  $('#figure-status').textContent=diagram?'Analytical diagram':'Concept illustration · still';
  $('#unavailable span').textContent=diagram?'Diagram':'Still view';
  if(!diagram)return;
  const w=ui.stage.clientWidth, h=ui.stage.clientHeight, scale=Math.min(w/8,h/5.8);
  const angle=s.angle*Math.PI/180, r=s.triangle?1.7:0;
  const pt=(x,offset=0,a=0)=>[w*.5+scale*(.8*x-.6*offset*Math.sin(a)),
    h*.60+scale*(.3*x-offset*(.8660254*Math.cos(a)-.4*Math.sin(a)))];
  referenceDiagram([pt(-3.7),pt(3.7),pt(0,r),pt(0,r,angle),pt(0,2.85),pt(0,2.85,angle)]);
}
// Never put a generic spacecraft over a deep-linked study or a restored camera.
function preview(){
  if(ui.body.hasAttribute('data-ready')||s.view!=='evolution'||t!==0||s.compare!=null){
    delete ui.stage.dataset.entry;
    return;
  }
  ui.stage.dataset.entry=compactView(ui.stage.clientWidth,ui.stage.clientHeight)?'compact':'wide';
}
new ResizeObserver(()=>{preview();fallback()}).observe(ui.stage);
let captionFrame;
new ResizeObserver(()=>{
  cancelAnimationFrame(captionFrame);
  captionFrame=requestAnimationFrame(measureCaption);
}).observe($('.intro'));
function measureCaption(){
  if(s.view!=='evolution')return;
  const bottom=$('.intro').getBoundingClientRect().bottom-$('#main').getBoundingClientRect().top;
  ui.stage.style.setProperty('--caption-end',Math.ceil(bottom)+'px');
}
// A temporary framing preference. Never change the shared study URL, camera
// or analytical inputs just to make room for the geometry.
const framing=$('#focus-view');
let returnScroll=0;
function expandView(on,restoreScroll=true) {
  if(ui.body.classList.contains('expanded')===on)return;
  if(on)returnScroll=window.scrollY;
  ui.body.classList.toggle('expanded',on);
  pressed(framing,on);
  const label=on?'Restore controls':'Expand view';
  framing.title=label;
  framing.setAttribute('aria-label',label);
  framing.querySelector('use').setAttribute('href',on?'#icon-contract':'#icon-expand');
  if(on||restoreScroll)window.scrollTo(0,on?0:returnScroll);
  if(!on)measureCaption();
}
framing.addEventListener('click',()=>expandView(!ui.body.classList.contains('expanded')));
function still() {
  expandView(false);
  ui.body.dataset.ready='false';
  delete ui.stage.dataset.entry;
  $('#unavailable').hidden=false;
  showWipe();
  $('#model').tabIndex=-1;
  ui.lines.style.visibility=ui.labels.style.visibility='hidden';
  fallback();
  $('#angle').disabled=$('#isolate').disabled=ui.split.disabled=true;
}
async function mount() {
  if(loading||s.view==='research')return;
  loading=true;
  try {
    const {createScene}=await import('./scene.mjs');
    model?.dispose();
    if(ui.body.dataset.ready==='false'){
      const prior=$('#model');
      prior.replaceWith(prior.cloneNode(false));
    }
    const canvas=$('#model');
    model=createScene(canvas,{project,pick:name=>{stop();selectPart(name,false)},
      spin:on=>pressed($('#turn'),on),view:name=>$('#angle').value=name,lost:still,retry:mount});
    $('#angle').value='oblique';
    $('#poster').hidden=false;
    delete ui.body.dataset.ready;
    $('#unavailable').hidden=true;showWipe();
    $('#figure-status').textContent=studyLabel();ui.split.disabled=isolated;
    canvas.tabIndex=0;
    ui.lines.style.visibility=ui.labels.style.visibility='';
    $('#angle').disabled=$('#isolate').disabled=false;
    syncScene();
  }catch(err) {
    model=null;
    still();
    console.warn('The interactive illustration could not start.',err.message);
  }finally{loading=false}
}
function syncScene() {
  if(!model)return;
  const lab=s.view==='laboratory', alignment=lab&&s.study==='alignment';
  model.show({t:lab?(s.study==='heat'?2:1):t, split:lab?(alignment?0:s.study==='heat'?.72:.62):split,
    compare:s.view==='evolution'?s.compare:null,alignment,angle:s.angle,triangle:s.triangle,
    selected:s.view==='assembly'?s.selected:'', isolation:isolated});
}
function stop() {
  cancelAnimationFrame(timeline);timeline=0;playing=false;
  ui.run.setAttribute('aria-label','Play the configuration sequence');
  ui.run.querySelector('use').setAttribute('href','#icon-play');
}
function setPosition(value) {
  t=value;
  if(!ui.body.hasAttribute('data-ready'))preview();
  ui.progress.value=Math.round(t*100);
  $('.timeline').style.setProperty('--position',t/3*100+'%');
  ui.progress.setAttribute('aria-valuetext',chapters[Math.round(t)].name);
  syncScene();
}
function ease(r) {return r*r*(3-2*r)}
function movePosition(value) {
  stop();
  const from=t;
  if (reduced.matches||Math.abs(value-t)<.001) return setPosition(value);
  let start;
  function advance(now) {
    start??=now;
    const q=Math.min(1,(now-start)/(800+Math.abs(value-from)*225));
    setPosition(from+(value-from)*ease(q));
    if(q<1)timeline=requestAnimationFrame(advance);
  }
  timeline=requestAnimationFrame(advance);
}
function showWipe() {
  const on=s.view==='evolution' && s.compare!=null;
  $('#wipe').hidden=!on;
  $('#original').hidden=!(on && ui.body.dataset.ready==='false');
  ui.stage.classList.toggle('still-comparison',!$('#original').hidden);
  if(on)ui.stage.style.setProperty('--comparison',s.compare+'%');
  pressed($('#compare'),on);
  txt('#compare span',on?'Close comparison':'Compare');
  if(on){
    $('#wipe-position').value=s.compare;
    const [before,after]=all('#wipe span');
    before.style.left=s.compare/2+'%';after.style.left=(100+s.compare)/2+'%';
    before.hidden=s.compare<20;after.hidden=s.compare>80;
    $('#wipe').style.setProperty('--reveal',s.compare+'%');
    $('#wipe-position').setAttribute('aria-valuetext',s.compare+' percent original');
  }
}
function showStep(step) {
  s.step=step;
  if(!step)s.compare=null;
  fallback();
  showWipe();
  const c=chapters[step];
  const [line,last]=c.title.split('|');
  $('#intro-title').replaceChildren(line+' ',document.createElement('br'),last);
  $('#intro-text').textContent=c.description;
  $('#count').textContent=pad(step+1);
  $('#explore').href=encode({...s,view:'assembly',split:100,selected:step?c.part:''});
  $('#explore span').textContent=step?'Inspect '+({compute:'processor',cooling:'cooling',sensor:'imager'})[c.part]:'Inspect assembly';
  all('[data-step]').forEach(btn=>pressed(btn,Number(btn.dataset.step)===step));
}
function write(push=false) {
  const next=encode(s);
  const url=next==='/'?'/evolution/':next;
  if(location.pathname+location.search===new URL(url,location.href).pathname+new URL(url,location.href).search)return;
  history[push?'pushState':'replaceState'](null,'',url);
}
function runSequence() {
  if(playing){stop();movePosition(s.step);return}
  stop();
  if(t>=2.99){setPosition(0);showStep(0);write()}
  playing=true;
  ui.run.setAttribute('aria-label','Pause the configuration sequence');
  ui.run.querySelector('use').setAttribute('href','#icon-pause');
  let origin=t, first;
  function frame(now) {
    first??=now;
    const f=Math.min(1,Math.max(0,(now-first-1250)/1650));
    const target=Math.min(3,Math.floor(origin)+1);
    const pos=origin+(target-origin)*ease(f);
    if(f>0 && (!reduced.matches || f===1))setPosition(pos);
    if(s.step!==Math.round(t)){showStep(Math.round(t));write()}
    if(f===1){
      if(t>=3){stop();return}
      origin=t;first=now;
    }
    timeline=requestAnimationFrame(frame);
  }
  timeline=requestAnimationFrame(frame);
}
function spread(target,animate) {
  cancelAnimationFrame(tween);
  const start=performance.now(), from=split;
  function render(now) {
    const q=animate&&!reduced.matches?Math.min(1, Math.max(0,(now-start)/840)):1;
    split=from+(target-from)*ease(q);
    ui.split.value=Math.round(split*100);
    $('output').textContent=ui.split.value+'%';
    syncScene();
    if(q<1)tween=requestAnimationFrame(render);
  }
  render(start);
}

function selectPart(name,focus,keepIsolation=false) {
  if(s.view==='laboratory')return;
  expandView(false);
  if(s.view!=='assembly')navigate({view:'assembly',selected:name,split:0});
  else {
    s.selected=name;
    isolated=Boolean(name && keepIsolation && isolated);
    updatePart();
    write();
    syncScene();
  }
  if(focus)(name?$('#dismiss'):ui.parts).focus({preventScroll:true});
}
function updatePart() {
  ui.parts.replaceChildren(new Option('Inspect a part',''));
  for(const [key,[name]] of Object.entries(parts)) {
    if(key!=='sensor'||s.step===3)ui.parts.add(new Option(name,key));
  }
  ui.parts.value=s.selected;
  ui.card.hidden=!s.selected;
  if(s.selected) {
    const study=({compute:'time',cooling:'heat',frame:'alignment',sensor:'alignment',optics:'alignment'})[s.selected];
    const related=$('#related');
    related.hidden=!study;
    if(study){
      related.dataset.case=study;
      related.href=encode({...decode(''),view:'laboratory',step:s.step,study});
      related.querySelector('span').textContent=({time:'Time budget',heat:'Heat paths',alignment:'Alignment'})[study];
    }
    $('#part-heading').textContent=parts[s.selected][0];
    $('#part-copy').textContent=parts[s.selected][1];
  }
  $('#isolate span').textContent=isolated?'Show all parts':'Isolate part';
  $('#configuration span').textContent=chapters[s.step].name;
  ui.split.disabled=isolated || ui.body.dataset.ready==='false';
  ui.body.classList.toggle('has-part',!!s.selected);
}

const txt=(selector,value)=>$(selector).textContent=value;
function bar(label, value, full, units, branch, limit) {
  const b=document.createElement(branch?'button':'div');
  b.className='bar';
  const detail=document.createElement('span');
  detail.textContent=value.toFixed(units==='s'?2:3)+' '+units;
  b.append(label,detail);
  const rail=document.createElement('i');
  const fill=document.createElement('b');
  fill.style.width=100*value/full+'%';
  rail.append(fill);
  if(limit){
    const marker=document.createElement('em');
    marker.style.left=100*limit/full+'%';rail.append(marker);
  }
  b.append(rail);
  if (branch){
    b.dataset.branch=branch; pressed(b,branch===s.branch);
    b.addEventListener('click',()=>{s.branch=branch;updateLab();write();$('[data-branch='+branch+']').focus({preventScroll:true})});
  } else if($('#bars').children.length)b.classList.add('compare');
  $('#bars').append(b);
}
const materialNames=['Aluminum','Graphite 25 µm','Graphite 10 µm'];
function studyLabel(){
  return s.view==='laboratory' ? 'Concept geometry · '+({time:'ECA-2 analysis',heat:'Thermal analysis',alignment:'ADR-014 geometry'})[s.study] : 'Concept geometry';
}
function updateLab() {
  const clock=s.study==='time', alignment=s.study==='alignment';
  $('#deflection').hidden=!alignment;
  all('[data-study]').forEach(b=>pressed(b,b.dataset.study===s.study));
  $('#choices').replaceChildren();
  (clock?['With uncertainty','Nominal']:alignment?['On one line','Triangle']:materialNames).forEach((label,i)=>{
    const btn=document.createElement('button');
    btn.textContent=label;
    pressed(btn,clock?s.mode===(i?'nominal':'bounded'):alignment?s.triangle===!!i:s.material===i);
    btn.addEventListener('click',()=>{
      if(clock)s.mode=i?'nominal':'bounded';else if(alignment)s.triangle=!!i;else s.material=i;
      updateLab();write();$('#choices').children[i].focus({preventScroll:true});
    });
    $('#choices').append(btn);
  });
  $('#bars').replaceChildren();
  const note=document.createElement('small');
  if(alignment) {
    txt('#case-type','ADR-014  /  Geometry');
    txt('#case-title','Can you see the turn?');
    txt('#case-body','Rotate the frame around the dashed line. The large dots show the original and current positions of an off-axis target.');
    txt('#value',separation(s.angle).toFixed(2));
    txt('#unit','×');
    txt('#interpretation','Target shift / radius');
    $('#rotation').value=s.angle;txt('output[for=rotation]',s.angle+'°');
    note.textContent='Pose rank   '+(s.triangle?data.ranks.planar_triangle:data.ranks.two_points)+' of 6   ·   Exact 3D positions';
    txt('#finding',s.triangle?'Moving one reference off the axis makes rotation observable. Three identified, noncollinear points fix the ideal rigid pose. Accuracy still depends on measurement error.':'All three small reference points stay fixed as the target moves. More points on that same line would still miss the rotation.');
  } else if(clock) {
    const time=data.time;
    const v=timeCase(time,s.mode,s.branch);
    txt('#case-type','ECA-2  /  Analytical study');
    txt('#case-title','Can cooling finish in time?');
    txt('#case-body','The exchange takes 60 of the 80 seconds available. Can the instrument cool down in time, or is there time to abort?');
    txt('#value',v.active.toFixed(2));txt('#unit','s');
    txt('#interpretation',s.branch==='abort'?'No margin':s.mode==='nominal'?'Nominal completion':'Completion bound');
    bar('Commission',v.complete,100,'s','complete',time.limit);
    bar('Abort instead',time.abort,100,'s','abort',time.limit);
    note.textContent='│ 80 s limit   ·   Alternative branches';
    txt('#finding',s.branch==='abort'?'The assumed 20 seconds for abort use all the remaining time. Whether recovery would work is still unknown.':s.mode==='nominal'
      ?'The nominal calculation fits. Abort still uses the full 80 seconds, leaving no reserve.'
      :'The upper bound extends 9.04 seconds beyond the limit. The calculation cannot establish that the upgrade fits.');
  } else {
    const row=data.heat[s.material], v=compareMass(row);
    txt('#case-type','Thermal support  /  Analytical study');
    txt('#case-title','Is sharing lighter?');
    txt('#case-body','Compare one shared support and a short heat path with four local bypasses. Try a different conductor.');
    txt('#value',Math.abs(v.grams)>1000?(Math.abs(v.grams)/1000).toFixed(3):Math.abs(v.grams).toFixed(1));
    txt('#unit',Math.abs(v.grams)>1000?'kg':'g');
    txt('#interpretation','Shared is '+v.word);
    const top = Math.max(row.fixed_bulk_kg,row.shared_short_bulk_kg);
    bar('Shared',row.shared_short_bulk_kg,top,'kg');
    bar('Four local paths',row.fixed_bulk_kg,top,'kg');
    note.textContent='Ideal bulk mass   ·   0.02 K/W assumed contact loss';
    txt('#finding',s.material?'Compact supports with graphite reverse the comparison. Real fittings, joints and deployment hardware could change it again.':'Aluminum makes sharing look attractive. Try graphite before deciding which design to pursue.');
  }
  $('#bars').append(note);
  if(ui.body.dataset.ready!=='false')txt('#figure-status',studyLabel());
  fallback();syncScene();
}
function sources() {
  const time=s.study==='time', alignment=s.study==='alignment';
  const file=time?'successor/eca2':alignment?'foundations/minimum-support':'foundations/physical-support';
  txt('#source-title',time?'The interruption budget':alignment?'A hidden rotation':'The mass comparison');
  const box=$('#source-content');box.replaceChildren();
  const notes=alignment?[
    'A rigid carrier rotates around a line through two known reference points. The third point is either on that line or off it. Each observation is a labeled 3D position, not a camera pixel.',
    'An off-axis target at radius r moves through a chord of length 2r sin(θ/2). The readout divides this length by r. The drawing uses normalized coordinates, independent of the spacecraft dimensions.',
    'Solid and hollow marks show the current and original positions. This ideal construction assumes exact measurements. With noise, even a narrow triangle can leave a large ambiguity.'
  ]:time?[
    'ECA-2 models an essential heat load during a processing pause. This case assumes a temporary thermal path of 0.4 W/K, a 60 s exchange and a 20 s abort allowance.',
    'Completion includes cooling. The abort path is an alternative. The model bounds interruption time without measuring actual recovery or useful output.'
  ]:[
    'The 500 mm aluminum support can conduct only '+data.tube.toFixed(2)+' W at a 10 K difference in the ideal model. It cannot be the sole steady path for the required 100 W.',
    'The comparison instead uses a short shunt with the shared support. It counts only ideal member and conductor mass. The 0.02 K/W contact budget is a design target. The graphite thicknesses describe the reference sheets.',
    'Measured contact, hardware mass, strength and repeatability are unresolved. The telescope is a separate illustration.'
  ];
  for(const copy of notes){const p=document.createElement('p');p.textContent=copy;box.append(p)}
  for(const [label,path] of [['Read the method',time?'README.md':alignment?'service-overlap.md':'RESULT.md'],['Inspect the original values',alignment?'verification.json':'results.json']]){
    const a=document.createElement('a');a.href=record('research/'+file+'/'+path);a.target='_blank';a.rel='noopener';a.textContent=label+' ↗';box.append(a);
  }
  if(time){
    const a=document.createElement('a');a.href='/laboratory/upgrade/?step='+(s.branch==='abort'?'abort':'commission')+'&mode='+s.mode+'&evidence=1';
    a.textContent='Open the original walkthrough →';box.append(a);
  }
  $('#source-dialog').showModal();
}
function render(animate=false) {
  expandView(false,false);
  stop(); isolated=false;model?.spin(false);
  ui.body.dataset.view=s.view;
  for(const v of views)$('#'+v).hidden=v!==s.view;
  for(const a of all('nav a'))if(a.dataset.go===s.view)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
  document.title=({evolution:'Spacecraft that evolve | CARTAN Observatory',assembly:'Assembly | CARTAN',
    laboratory:'Laboratory | CARTAN',research:'Research record | CARTAN'})[s.view];
  cancelAnimationFrame(tween);
  if(s.view==='research'){delete ui.stage.dataset.entry;return}
  const screenText=studyLabel();
  if(!model&&!loading && ui.body.dataset.ready!=='false')mount();
  showStep(s.step);setPosition(s.step);
  updatePart();
  if(s.view==='laboratory')updateLab();
  spread(s.view==='assembly'?s.split/100:0,animate);
  if(ui.body.dataset.ready!=='false')txt('#figure-status',screenText);
}
function navigate(next) {
  const old=s.view;
  s={...s,selected:'',compare:null,...next};
  if(s.step!==3&&s.selected==='sensor')s.selected='';
  write(true);
  render(old!==s.view);
  if(old!==s.view&&!reduced.matches && ui.body.dataset.ready!=='false') {
    const block=$(({evolution:'.narrative',assembly:'.assembly-head',laboratory:'#case-copy',research:'.record-head'})[s.view]);
    block.animate([{opacity:.1,transform:'translateY(8px)'},{opacity:1,transform:'none'}],
      {duration:420,easing:'cubic-bezier(.22,.68,.16,1)'});
  }
  window.scrollTo(0,0);
}
all('[data-go]').forEach(a=>a.addEventListener('click',ev=>{
  if(ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.altKey||ev.button)return;
  ev.preventDefault();
  const dest=a.dataset.go;
  if(dest==='assembly'&&a.id==='explore'&&s.step)navigate({view:dest,selected:chapters[s.step].part,split:100});
  else navigate({view:dest,split:100});
}));
all('[data-case]').forEach(a=>a.addEventListener('click',ev=>{
  if(ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.altKey||ev.button)return;
  ev.preventDefault();navigate({view:'laboratory',study:a.dataset.case});
}));
all('[data-step]').forEach(btn=>btn.addEventListener('click',()=>{
  showStep(+btn.dataset.step);movePosition(s.step);write();
}));
all('[data-study]').forEach(btn=>btn.addEventListener('click',()=>{
  s.study=btn.dataset.study;updateLab();write(true);
}));
ui.progress.addEventListener('input',()=>{
  stop();const v=ui.progress.value/100;setPosition(v);
  if(Math.round(t)!==s.step)showStep(Math.round(t));write();
});
ui.progress.addEventListener('change',()=>movePosition(s.step));
ui.progress.addEventListener('keydown',ev=>{
  const inc={ArrowLeft:-1,ArrowDown:-1,ArrowRight:1,ArrowUp:1}[ev.key];
  if(inc){ev.preventDefault();const value=Math.max(0,Math.min(3,s.step+inc));showStep(value);movePosition(value);write()}
});
$('#compare').addEventListener('click',()=>{
  stop();
  if(!s.step)showStep(3);
  s.compare=s.compare==null?(s.step===3?31:50):null;
  showWipe();setPosition(s.step);write();
});
$('#wipe-position').addEventListener('input',ev=>{s.compare=+ev.target.value;showWipe();syncScene();write()});
$('#rotation').addEventListener('input',ev=>{s.angle=+ev.target.value;updateLab();write()});
ui.run.addEventListener('click',runSequence);
ui.split.addEventListener('input',()=>{s.split=+ui.split.value;spread(s.split/100,false);write()});
ui.parts.addEventListener('change',()=>selectPart(ui.parts.value,false,true));
// Walk the options actually available at this step. Stay in inspection when
// comparing isolated parts. The blank option still returns to the full craft.
function adjacentPart(direction) {
  const count=ui.parts.options.length-1;
  const index=ui.parts.selectedIndex;
  const next=index===0?(direction===1?1:count):1+(index-1+direction+count)%count;
  selectPart(ui.parts.options[next].value,false,true);
}
$('#previous-part').addEventListener('click',()=>adjacentPart(-1));
$('#next-part').addEventListener('click',()=>adjacentPart(1));
$('#configuration').addEventListener('click',()=>navigate({view:'evolution'}));
$('#dismiss').addEventListener('click',()=>selectPart('',true));
$('#isolate').addEventListener('click',()=>{
  isolated=!isolated;
  updatePart();syncScene();
});
$('#angle').addEventListener('change',ev=>model?.setCamera(ev.target.value));
$('#turn').addEventListener('click',()=>model?.spin($('#turn').getAttribute('aria-pressed')!=='true'));
$('#reset').addEventListener('click',()=>{$('#angle').value='oblique';model?.setCamera('oblique')});
$('#larger').addEventListener('click',()=>model?.changeZoom(1.15));
$('#smaller').addEventListener('click',()=>model?.changeZoom(1/1.15));
$('#retry').addEventListener('click',mount);
$('#evidence').addEventListener('click',sources);
$('#film').addEventListener('click',()=>{
  stop();model?.spin(false);$('#cinema').showModal();
  ui.video.src='/assets/cartan/cartan-hero-'+(innerWidth<650?'mobile-540p':'desktop-720p')+'.mp4';
  ui.video.play().catch(()=>{ /* Native controls remain available. */ });
});
$('#cinema').addEventListener('close',()=>{ui.video.pause();ui.video.removeAttribute('src');ui.video.load()});
let feedback;
$('#share').addEventListener('click',async()=>{
  try{
    await navigator.clipboard.writeText(location.href);txt('#share span','Copied');
    $('#share').classList.add('copied');
    clearTimeout(feedback);feedback=setTimeout(()=>{
      $('#share').classList.remove('copied');txt('#share span','Copy link');
    },1700);
  }catch{window.prompt('Copy this study link',location.href)}
});
addEventListener('popstate',()=>{s=decode(location.search);render()});
addEventListener('keydown',ev=>{
  if(ev.key==='Escape'&&!$('dialog[open]')) {
    if(ui.body.classList.contains('expanded')){
      expandView(false);framing.focus({preventScroll:true});return;
    }
    stop();model?.spin(false);
    if(s.selected)selectPart('',true);
    if(s.compare!=null){s.compare=null;showWipe();syncScene();write();$('#compare').focus()}
  }
});
document.addEventListener('visibilitychange',()=>{if(document.hidden){stop();ui.video.pause()}});
addEventListener('pagehide',e=>{if(!e.persisted)model?.dispose()});
if(navigator.connection?.saveData){still();txt('#retry','Enable 3D')}
render();
