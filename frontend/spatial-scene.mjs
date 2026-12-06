import {placeAnnotation} from './scene-annotation.mjs';
import {sceneMesh,cameraFor,svgScene,clamp} from './scene-geometry.mjs';
import {pickScenePart} from './scene-picking.mjs';

/** Owns only drawing and transient pointer preview. Committed state stays in URL.
 * Fallback and GPU use the same mesh, camera, selection and hit-test geometry. */
export function mountSpatialScene({root,commit,select,window:w=window,loadRenderer=()=>import('./webgl-scene.mjs')}){
  const d=root.ownerDocument,viewport=root.querySelector('#spatial-viewport'),svg=root.querySelector('.module-drawing');
  viewport.tabIndex=0;
  viewport.setAttribute('aria-describedby','scene-function');
  viewport.setAttribute('aria-label','Spatial schematic. Drag to rotate, tap a part to select it. View controls offer rotation without dragging. Arrow keys rotate; Home resets.');
  root.dataset.input='orbit';
  const canvas=d.createElement('canvas');canvas.className='spatial-canvas';canvas.hidden=true;
  canvas.setAttribute('role','img');canvas.setAttribute('aria-label','Interactive spatial schematic of the module, host and support. Geometry is unverified. The adjacent controls provide every action.');
  viewport.append(canvas);
  const reduced=w.matchMedia('(prefers-reduced-motion: reduce)'),forced=w.matchMedia('(forced-colors: active)');
  let state={},camera=cameraFor(),mesh=sceneMesh(),layout='joined',renderer=null,load=null,raf=0,revision=0,active=false,disposed=false,contextLost=false,unavailable=false,drag=null,draws=0;
  const removers=[];
  const on=(target,name,fn,options)=>{target.addEventListener(name,fn,options);removers.push(()=>target.removeEventListener(name,fn,options));};
  const size=()=>({width:viewport.clientWidth||960,height:viewport.clientHeight||720});
  function draw(){
    if(!active||disposed||d.hidden)return;
    const {width,height}=size(),theme=d.documentElement.dataset.theme==='dark'?'dark':'light';draws++;
    let success=false;
    if(renderer&&state.render!=='drawing'&&!forced.matches&&!w.navigator.connection?.saveData){
      try{success=renderer.draw(mesh,camera,state.part,width,height,w.devicePixelRatio||1,theme);}catch{success=false;}
    }
    if(success){canvas.hidden=false;svg.setAttribute('hidden','');root.dataset.renderer='spatial';}
    else {
      canvas.hidden=true;svg.removeAttribute('hidden');root.dataset.renderer='drawing';
      svg.setAttribute('viewBox',`0 0 ${width} ${height}`);
      svg.innerHTML='<title id="module-drawing-title">Module, host and independent transfer support</title><desc id="module-drawing-desc">A spatial relationship schematic in arbitrary drawing units. No qualified geometry, physical state or operation is depicted.</desc>'+svgScene(mesh,camera,width,height,state.part,theme);
    }
    const label=d.querySelector('#scene-annotation'),leader=d.querySelector('#annotation-leader');
    if(label&&leader){
      const placement=state.view==='laboratory'&&state.selected?placeAnnotation(mesh,camera,width,height,state.part):{kind:'compact'};
      label.dataset.placement=placement.kind;
      label.style.removeProperty('left');label.style.removeProperty('top');
      if(placement.kind==='leader'){
        const {point,label:box,bend,end}=placement;
        label.style.left=box.x+'px';label.style.top=box.y+'px';
        leader.setAttribute('viewBox',`0 0 ${width} ${height}`);
        leader.querySelector('path').setAttribute('d',`M${point.x} ${point.y} L${bend.x} ${bend.y} L${end.x} ${end.y}`);
        leader.querySelector('circle').setAttribute('cx',point.x);leader.querySelector('circle').setAttribute('cy',point.y);
        leader.removeAttribute('hidden');
      }else leader.setAttribute('hidden','');
    }
    root.dataset.draws=String(draws);
  }
  function cancel(){
    revision++;if(raf)w.cancelAnimationFrame(raf);raf=0;
    const abandoned=drag;drag=null;
    delete root.dataset.dragging;
    if(abandoned&&viewport.hasPointerCapture?.(abandoned.id))viewport.releasePointerCapture(abandoned.id);
  }
  async function enhance(){
    if(renderer||load||disposed||contextLost||unavailable||state.render==='drawing'||forced.matches||w.navigator.connection?.saveData||typeof w.WebGL2RenderingContext!=='function')return;
    load=loadRenderer().then(({createGLScene})=>{
      if(disposed||contextLost||!active||state.render==='drawing'||forced.matches||w.navigator.connection?.saveData)return;
      renderer=createGLScene(canvas);unavailable=!renderer;draw();
    }).catch(()=>{renderer=null;unavailable=true;draw();}).finally(()=>{load=null;});
    return load;
  }
  function update(next,{animate=false}={}){
    cancel();state=next;active=!['home','vision'].includes(next.view);
    if(!active)return;
    if((next.layout??'joined')!==layout){layout=next.layout??'joined';mesh=sceneMesh(layout);}
    const target=cameraFor(next),start=camera;
    const angularDistance=Math.max(Math.abs(start.yaw-target.yaw),Math.abs(start.pitch-target.pitch));
    const shouldMove=animate&&angularDistance<=75&&!reduced.matches&&!forced.matches&&state.render!=='drawing'&&!w.navigator.connection?.saveData&&renderer&&
      (Math.abs(start.yaw-target.yaw)>1||Math.abs(start.pitch-target.pitch)>1);
    if(!shouldMove){camera=target;draw();}
    else {
      const token=revision,at=w.performance.now();
      const tick=now=>{
        if(disposed||!active||token!==revision)return;
        const t=Math.min(1,(now-at)/320),k=1-(1-t)**3;
        camera=t===1?target:{...target,yaw:start.yaw+(target.yaw-start.yaw)*k,pitch:start.pitch+(target.pitch-start.pitch)*k};draw();
        raf=t<1?w.requestAnimationFrame(tick):0;
      };raf=w.requestAnimationFrame(tick);
    }
    void enhance();
  }
  const rollback=()=>{cancel();camera=cameraFor(state);draw();};
  const pick=e=>{
    const rect=viewport.getBoundingClientRect(),{width,height}=size();
    return pickScenePart(mesh,camera,width,height,e.clientX-rect.left,e.clientY-rect.top,e.pointerType==='touch'?12:0);
  };
  // A second finger may land outside the stage. Leave the entire gesture to
  // native browser zoom; neither remaining contact can become an accidental tap.
  on(d,'pointerdown',e=>{if(drag&&e.pointerType==='touch'&&e.pointerId!==drag.id)rollback();},{capture:true,passive:true});
  on(viewport,'pointerdown',e=>{
    if(!active||e.button!==0||e.isPrimary===false)return;cancel();
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,start:camera,moved:false,slop:e.pointerType==='touch'?8:4,part:pick(e)};
    // Capture the persistent ancestor, not a polygon replaced by the next draw.
    try{viewport.setPointerCapture?.(e.pointerId);}catch{/* Native controls remain available when capture is unavailable. */}
  });
  function move(e){
    if(!drag||e.pointerId!==drag.id)return false;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if(!drag.moved&&Math.hypot(dx,dy)<drag.slop)return false;
    drag.moved=true;root.dataset.dragging='true';
    camera={...drag.start,yaw:clamp(drag.start.yaw+dx*.35,-175,175),pitch:clamp(drag.start.pitch+dy*.2,-15,65)};
    return true;
  }
  on(viewport,'pointermove',e=>{
    if(!move(e))return;
    if(!raf)raf=w.requestAnimationFrame(()=>{raf=0;draw();});
  });
  on(viewport,'pointerup',e=>{
    if(!drag||e.pointerId!==drag.id)return;
    move(e);const finished=drag;cancel();
    if(finished.moved){draw();commit({az:Math.round(camera.yaw),el:Math.round(camera.pitch)},{replace:true});return;}
    const part=pick(e);
    if(part&&part===finished.part){
      // SVG descendants are not consistently focusable across input/browser
      // combinations. Record the stable object as the inspector's return point.
      viewport.focus({preventScroll:true});
      if(select)select(part);else commit({part,selected:true,view:'laboratory',panel:null});
    }
  });
  on(viewport,'pointercancel',e=>{if(drag?.id===e.pointerId)rollback();});
  on(viewport,'lostpointercapture',e=>{
    if(drag?.id===e.pointerId)rollback();
  });
  on(w,'blur',()=>{if(drag)rollback();});
  for(const button of d.querySelectorAll('[data-orbit]')){button.disabled=false;on(button,'click',()=>{
    if(!active)return;const c=cameraFor(state),direction=button.dataset.orbit;
    commit({az:clamp(c.yaw+(direction==='left'?-15:direction==='right'?15:0),-175,175),el:clamp(c.pitch+(direction==='up'?-8:direction==='down'?8:0),-15,65)},{replace:true});
  });}
  on(viewport,'keydown',e=>{
    if(!active||!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home'].includes(e.key))return;
    e.preventDefault();e.stopPropagation();
    if(e.key==='Home'){commit({camera:'overview',az:undefined,el:undefined});return;}
    const c=cameraFor(state);commit({az:clamp(c.yaw+(e.key==='ArrowLeft'?-15:e.key==='ArrowRight'?15:0),-175,175),el:clamp(c.pitch+(e.key==='ArrowUp'?-8:e.key==='ArrowDown'?8:0),-15,65)},{replace:true});
  });
  on(canvas,'webglcontextlost',e=>{e.preventDefault();contextLost=true;renderer?.dispose();renderer=null;cancel();camera=cameraFor(state);draw();});
  const refresh=()=>{if(active&&!disposed)update(state);};
  on(d,'cartan:themechange',refresh);
  on(canvas,'webglcontextrestored',()=>{contextLost=false;unavailable=false;refresh();});
  on(reduced,'change',refresh);on(forced,'change',refresh);
  if(w.navigator.connection?.addEventListener)on(w.navigator.connection,'change',refresh);
  on(d,'visibilitychange',()=>{cancel();if(!d.hidden)refresh();});
  if(typeof w.ResizeObserver==='function'){
    const observer=new w.ResizeObserver(()=>{cancel();camera=cameraFor(state);draw();});observer.observe(viewport);removers.push(()=>observer.disconnect());
  }else on(w,'resize',()=>{cancel();camera=cameraFor(state);draw();});
  return {update,suspend(){active=false;cancel();},dispose(){disposed=true;cancel();delete root.dataset.input;renderer?.dispose();renderer=null;removers.forEach(off=>off());canvas.remove();},
    diagnostics:()=>({draws,active,pendingFrame:Boolean(raf),renderer:renderer?'webgl2':'svg',triangles:mesh.reduce((n,f)=>n+f.points.length-2,0)})};
}
