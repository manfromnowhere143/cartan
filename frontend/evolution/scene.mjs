import * as T from 'three';
import {compactView} from './framing.mjs';
import { createObservatory } from './observatory.mjs';

export const cameras = {
  oblique: [43, 32], aperture: [0, 2], plan: [0, 89.8], profile: [87, 13]
};
const rad = Math.PI / 180;
const clamp = (x,a,b) => Math.max(a,Math.min(b,x));
const vec = (x,y,z) => new T.Vector3(x,y,z);

// Large strip lights exist only in the reflection map. They never move with the camera.
function studio(renderer) {
  const room = new T.Scene();
  room.background = new T.Color(0x1f2125);
  // Feather the actual studio emitters before filtering the reflection map.
  // A broad shoulder on machined edges and a thin kicker on the dark side
  // survive downsampling. No screen-space glow or per-frame lights.
  function strip(x,y,z,w,h,power,tint=0xffffff) {
    const shape=new T.PlaneGeometry(w,h,12,8), uv=shape.attributes.uv;
    const colors=[], light=new T.Color(tint);
    for(let i=0;i<uv.count;i++){
      const u=2*uv.getX(i)-1, v=2*uv.getY(i)-1;
      const gain=power*(1-u**6)*(1-v**4)*(.97-.23*v);
      colors.push(gain*light.r,gain*light.g,gain*light.b);
    }
    shape.setAttribute('color',new T.Float32BufferAttribute(colors,3));
    const panel=new T.Mesh(shape,new T.MeshBasicMaterial({vertexColors:true}));
    panel.position.set(x,y,z);
    panel.lookAt(0,0,0);
    room.add(panel);
  }
  strip(-4,6,2,9.7,5.8,6.3,0xfffcf8);
  strip(2,5,-5,12,2.5,9,0xeff3ff);
  strip(6,1,1,2.6,9,2.8);
  strip(-7,-2,-5,8,1.7,4.4);
  strip(0,0,8,8.7,.86,2.2);
  strip(0,-6,1,5,8,.55,0xe0e8fa);
  strip(4.5,-2.5,4.5,.52,6,3.4,0xf2f6ff);
  const pmrem = new T.PMREMGenerator(renderer);
  const map = pmrem.fromScene(room,.03,.1,30,{size:128});
  pmrem.dispose();
  room.children.forEach(m=>{m.material.dispose(); m.geometry.dispose()});
  return map;
}

export function createScene(canvas, handlers) {
  const renderer = new T.WebGLRenderer({canvas, alpha:true, antialias:true, powerPreference:'low-power'});
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.01;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFShadowMap;
  const scene = new T.Scene(), camera = new T.PerspectiveCamera(26,1,.2,100);
  const observatory = createObservatory();
  const {root,parts} = observatory;
  scene.add(root);
  const env=studio(renderer);
  scene.environment=env.texture;
  scene.environmentIntensity=.74;
  const key = new T.DirectionalLight(0xfffcf7,2.92);
  key.position.set(-4,8,5);
  key.castShadow = true;
  key.shadow.mapSize.set(1024,1024);
  Object.assign(key.shadow.camera,{left:-7,right:7,top:6,bottom:-6,near:.1,far:24});
  key.shadow.normalBias=.009;
  key.shadow.bias=-.00015;
  key.shadow.radius=1.65;
  // Shadow depth depends on the light and the casters, never the eye.
  // The before/after wipe needs two distinct maps while both sides are in use.
  const proposed=key.shadow;
  proposed.autoUpdate=false;
  let original, lastPose;
  function lightFor(pose) {
    key.shadow=proposed;
    if (!lastPose || pose.t!==lastPose.t || pose.split!==lastPose.split ||
        pose.tilt!==lastPose.tilt || pose.only!==lastPose.only) {
      proposed.needsUpdate=true;
      lastPose=pose;
    }
  }
  function releaseOriginal() {
    original?.dispose();
    original=null;
  }
  scene.add(key);
  const rim = new T.DirectionalLight(0xe8eeff,2.65);
  rim.position.set(2,4,-6);
  scene.add(rim, new T.HemisphereLight(0xffffff,0x626877,.42));
  const subdued=new Map();
  for(const p of parts)for(const m of p.children){
    const material=m.material;
    m.userData.original=material;
    if (!subdued.has(material)) {
      const quiet=material.clone();
      quiet.color.multiplyScalar(.185);
      quiet.envMapIntensity=.21;
      subdued.set(material,quiet);
    }
  }
  const cast = new T.Raycaster();
  const events = new AbortController();
  const on = (event,fn,settings) => canvas.addEventListener(event,fn,{...settings,signal:events.signal});
  let width=0, height=0, frame=0, lost=false, spinning=false, last=0;
  let [az,el]=cameras.oblique, framing=1;
  let zoom=1, state={t:0, split:0, selected:null, isolation:false};
  const active = new Map();
  let drag=null, flight=null;
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  // A camera move is finite and interruptible. Direct manipulation always wins.
  function freeOrbit(){
    flight=null;
    handlers.view?.('free');
  }
  function advanceCamera(now){
    if(!flight)return;
    const t=motion.matches?1:clamp((now-flight.start)/640,0,1);
    const q=t*t*(3-2*t);
    az=flight.az+q*flight.turn;
    el=flight.el+q*(flight.elevation-flight.el);
    zoom=flight.zoom+q*(1-flight.zoom);
    framing=flight.framing+q*(flight.target-flight.framing);
    if(t===1)flight=null;
  }

  // Changing the drawing buffer discards its contents. Let the observer
  // request a frame and only size the buffer inside the draw that fills it.
  function draw(now) {
    frame=0;
    if (lost || document.hidden) return;
    const w=canvas.clientWidth, h=canvas.clientHeight;
    if (!w || !h) return;
    const ratio=Math.min(window.devicePixelRatio||1, 2, Math.sqrt(2900000/(w*h)));
    const pw=Math.floor(w*ratio), ph=Math.floor(h*ratio);
    if(canvas.width!==pw || canvas.height!==ph)renderer.setSize(pw,ph,false);
    width=w; height=h;
    camera.aspect=w/h;
    advanceCamera(now);
    if (spinning) {
      if (last) az+=Math.min(60,now-last)*.012;
      last=now;
    }
    const {t,split,selected,isolation} = state;
    observatory.update(t,split,selected,isolation);
    for(const part of parts) for(const m of part.children){
      const normal=m.userData.original;
      m.material=selected && part.name!==selected ? subdued.get(normal) : normal;
    }
    const tiltAngle=state.alignment?state.angle*rad:0;
    root.rotation.x=tiltAngle;
    root.position.set(0,-.9*Math.sin(tiltAngle),.9*Math.cos(tiltAngle)-.9);
    root.updateMatrixWorld();
    const target = vec(0,0,-.46);
    // Interpolate the phone offset as part of the camera move. Applying
    // the destination offset up front would create a 10° cut on the first tap.
    const compact=compactView(width,height) && !state.alignment ? framing : 0;
    const angle = (az+10*compact)*rad, tilt=(el+5*compact)*rad;
    const direction=vec(Math.sin(angle)*Math.cos(tilt), Math.sin(tilt), Math.cos(angle)*Math.cos(tilt));
    if (isolation && selected) {
      const bounds=new T.Box3();
      for(const p of parts) if(p.visible)bounds.expandByObject(p);
      if(!bounds.isEmpty())bounds.getCenter(target);
    }
    camera.position.copy(direction).multiplyScalar(18).add(target);
    camera.lookAt(target);
    camera.zoom=1;
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld();
    // Fit a common envelope across changes. Avoid camera jumps during handover.
    let range=0;
    function include(v) {
      v.project(camera);
      range = Math.max(range, Math.abs(v.x), Math.abs(v.y));
    }
    if(isolation) {
      for(const p of parts) if (p.visible) {
        const b = new T.Box3().setFromObject(p);
        for(const x of [b.min.x,b.max.x]) for(const y of [b.min.y,b.max.y])
          for(const z of [b.min.z,b.max.z]) include(vec(x,y,z));
      }
    } else {
      for(const sign of [-1,1]) for(const z of [-1.69,-.09])
        include(vec(sign*(5.06+split*1.27),.49*split,z-.21*split));
      for(const z of [2.41+split*1.52,-2.16-split*.79]) for(let i=0;i<8;i++)
        include(vec(Math.cos(i*.785),Math.sin(i*.785),z));
      include(vec(0,1.55+split*1.48,-1.63));
      if(split)for(const side of [-1,1])
        include(vec(side*1.28*split,1.55+split*1.48,-1.63-split*.27));
      include(vec(2.22,1.08,.4));
    }
    if(state.alignment) {
      // Bound every possible viewpoint of the rotated barrel and the annotation
      // points. All slider angles share the same scale at a fixed camera.
      for (let i=0;i<=12;i++) {
        const q=i*Math.PI/24;
        for(let k=0;k<8;k++){
          const v=vec(Math.cos(k*Math.PI/4),Math.sin(k*Math.PI/4),3.3);
          include(v.applyAxisAngle(vec(1,0,0),q).add(vec(0,0,-.9)));
        }
        include(vec(0,2.85*Math.cos(q),2.85*Math.sin(q)-.9));
      }
    }
    camera.zoom = .93*zoom/Math.max(range,.08);
    camera.updateProjectionMatrix();
    lightFor({t,split,tilt:tiltAngle,only:isolation?selected:''});
    if(state.compare!=null){
      // The two configurations use the very same projection, including user orbit
      // and zoom. Clip in buffer pixels so the DOM handle stays registered at 2x.
      const edge=Math.round(state.compare*pw/100);
      renderer.setScissorTest(true);
      if(edge>0){
        if(!original){
          original=proposed.clone();
          original.autoUpdate=false;
          original.needsUpdate=true;
        }
        key.shadow=original;
        observatory.update(0,0,null,false);
        renderer.setScissor(0,0,edge,ph);
        renderer.render(scene,camera);
      }
      key.shadow=proposed;
      observatory.update(t,split,selected,isolation);
      if(edge<pw){
        renderer.setScissor(edge,0,pw-edge,ph);
        renderer.render(scene,camera);
      }
      renderer.setScissorTest(false);
    } else {
      if(original)releaseOriginal();
      renderer.render(scene,camera);
    }
    const projected={};
    for(const part of parts) if(part.visible && !(part.name in projected)) {
      const pt=part.userData.anchor.clone().applyMatrix4(part.matrixWorld).project(camera);
      projected[part.name]=[(pt.x+1)*width/2,(1-pt.y)*height/2];
    }
    const landmarks=[];
    if (state.alignment) {
      const a=state.angle*rad;
      // A schematic overlay, with its own normalized coordinates. Never use
      // a picked mesh vertex to compute the analytical displacement.
      const projectAt=(x,r,theta)=>{
        const v=vec(x,r*Math.cos(theta),r*Math.sin(theta)-.9).project(camera);
        return [(v.x+1)*width/2,(1-v.y)*height/2];
      };
      landmarks.push(projectAt(-3.7,0,0),projectAt(3.7,0,0),
        projectAt(0,state.triangle?1.7:0,0),projectAt(0,state.triangle?1.7:0,a),
        projectAt(0,2.85,0),projectAt(0,2.85,a));
    }
    handlers.project?.(projected,width,height,az,el,zoom,landmarks);
    if (spinning || flight) request();
  }
  function request() {
    if (!frame && !lost && !document.hidden) frame=requestAnimationFrame(draw);
  }
  function spin(v) {
    if(v)freeOrbit();
    spinning=v;
    last=0;
    handlers.spin?.(v);
    request();
  }
  function pick(ev) {
    const r=canvas.getBoundingClientRect();
    cast.setFromCamera(new T.Vector2(2*(ev.clientX-r.left)/r.width-1,1-2*(ev.clientY-r.top)/r.height),camera);
    const hit=cast.intersectObjects(parts.filter(p=>p.visible),true)[0];
    return hit?.object.parent.name;
  }
  function changeZoom(factor) {flight=null;zoom=clamp(zoom*factor,.65,2.8);request()}
  function orbit(dx,dy) {freeOrbit();az+=dx;el=clamp(el+dy,-89.8,89.8);request()}
  function distance() {
    const [a,b]=active.values();
    return Math.max(1,Math.hypot(a.x-b.x,a.y-b.y));
  }
  on('pointerdown',e=>{
    if (e.button!==0) return;
    spin(false);
    flight=null;
    active.set(e.pointerId,{x:e.clientX,y:e.clientY});
    canvas.setPointerCapture(e.pointerId);
    if (active.size===1) drag={x:e.clientX,y:e.clientY,az,el,zoom,moved:false};
    else {drag.moved=true;drag.distance=distance();drag.zoom=zoom}
  });
  on('pointermove',e=>{
    if(!active.has(e.pointerId)||!drag) return;
    active.set(e.pointerId,{x:e.clientX,y:e.clientY});
    if(active.size>=2) {
      zoom=clamp(drag.zoom*distance()/drag.distance,.65,2.8);
      request(); return;
    }
    if(drag.distance) return;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if (!drag.moved && Math.hypot(dx,dy)>5){drag.moved=true;freeOrbit()}
    if (drag.moved) {
      az=drag.az-dx*.31;
      el=clamp(drag.el+dy*.31,-89.8,89.8);
      request();
    }
  });
  function end(e) {
    if(!active.delete(e.pointerId)) return;
    if(e.type==='pointerup' && !drag.moved && !active.size && Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<=5) {
      const name=pick(e);
      if(name && (state.compare==null || state.compare<=(e.clientX-canvas.getBoundingClientRect().left)/width*100))handlers.pick?.(name);
    }
    if(!active.size) drag=null;
  }
  for(const event of ['pointerup','lostpointercapture','pointercancel']) on(event,end);
  on('wheel',e=>{
    if(e.ctrlKey || e.metaKey) return;
    if (document.documentElement.scrollHeight>innerHeight+2) return;
    e.preventDefault();changeZoom(Math.exp(clamp(-e.deltaY*.0015,-.2,.2)));
  },{passive:false});
  on('keydown',e=>{
    const delta={ArrowLeft:[12,0],ArrowRight:[-12,0],ArrowUp:[0,10],ArrowDown:[0,-10]}[e.key];
    if(delta) {e.preventDefault();spin(false);orbit(...delta)}
    if(e.key==='+'||e.key==='=')changeZoom(1.15);
    if(e.key==='-')changeZoom(1/1.15);
    if(e.key==='Home')setCamera('oblique');
  });
  on('webglcontextlost',e=>{e.preventDefault();lost=true;spin(false);handlers.lost?.()});
  on('webglcontextrestored',()=>handlers.retry?.());
  function setCamera(name) {
    spin(false);
    const [heading,elevation]=cameras[name] || cameras.oblique;
    const turn=((heading-az)%360+540)%360-180;
    const target=name==='oblique'?1:0;
    handlers.view?.(name);
    if(motion.matches || (Math.abs(turn)<.01 && Math.abs(el-elevation)<.01 && zoom===1 && framing===target)){
      flight=null;az=heading;el=elevation;zoom=1;framing=target;
    } else {
      flight={start:performance.now(),az,el,zoom,turn,elevation,framing,target};
    }
    request();
  }
  const observer=new ResizeObserver(()=>{
    if(width!==canvas.clientWidth || height!==canvas.clientHeight)request();
  });
  observer.observe(canvas);
  document.addEventListener('visibilitychange',()=>{last=0;request()},{signal:events.signal});
  request();
  return {
    show(next){state=next; request()},
    setCamera, spin, changeZoom, orbit,
    dispose() {
      lost=true; cancelAnimationFrame(frame); observer.disconnect();events.abort();
      const materials=new Set([...subdued.keys(),...subdued.values()]);
      root.traverse(m=>{if(m.isMesh){m.geometry.dispose();materials.add(m.material)}});
      for (const m of materials) {m.map?.dispose();m.dispose()}
      releaseOriginal(); proposed.dispose(); env.dispose(); renderer.dispose();
    }
  };
}
