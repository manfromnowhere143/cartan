const $=selector=>document.querySelector(selector);
const reduced=matchMedia('(prefers-reduced-motion: reduce)');

// The Observatory mesh is optional. It never participates in the calculations.
// Only request the existing local renderer once the Mission comes into view.
async function inspect(){
  const figure=$('.scanner'), model=$('#assembly-model'), controls=$('.instruments');
  const note=figure.querySelector('figcaption'), original='Select a part to see which services it depends on.';
  const captions={
    '':original,
    sensor:'The second imager must agree with the first on where each observation points.',
    compute:'A faster processor can handle more images, but its thermal contact can change during a swap.',
    cooling:'The new radiator needs a path for heat during the handover as well as after it.'
  };
  const buttons=Array.from(controls.querySelectorAll('button'));
  const destination=figure.querySelector('.assembly-link');
  const assembly=new URL(destination.href);
  function linkTo(part){
    const url=new URL(assembly);
    if(part)url.searchParams.set('part',part);
    destination.href=url.href;
    destination.querySelector('span').textContent=part?'View in assembly':'Inspect the assembly';
  }
  let scene;
  function fallback(){
    figure.classList.remove('interactive');
    controls.hidden=true;linkTo('');
    model.tabIndex=-1;
    note.textContent='A second imager shares the observatory’s power, data and cooling.';
  }
  function select(id){
    const part=Object.hasOwn(captions,id)?id:'';
    for(const button of buttons)button.setAttribute('aria-pressed',String(button.dataset.part===part));
    scene.show({t:3,split:part?0:1,selected:part,isolation:Boolean(part)});
    scene.setCamera(part==='sensor'?'aperture':'oblique');
    note.textContent=captions[part];linkTo(part);
    if(!reduced.matches)model.animate([{opacity:.55},{opacity:1}],{duration:340});
  }
  try{
    const {createScene}=await import('../evolution/scene.mjs');
    scene=createScene(model,{
      project(){
        if(figure.classList.contains('interactive'))return;
        figure.classList.add('interactive');model.tabIndex=0;controls.hidden=false;note.textContent=original;
      },
      pick(id){select(buttons[0].getAttribute('aria-pressed')==='true'?id:'')},
      lost:fallback
    });
    scene.show({t:3,split:1,selected:'',isolation:false});
    for(const button of buttons)button.addEventListener('click',()=>select(button.dataset.part));
    addEventListener('pagehide',e=>{if(!e.persisted)scene.dispose()});
  }catch{scene?.dispose();fallback()}
}
if(!navigator.connection?.saveData && !/^(slow-)?2g$/.test(navigator.connection?.effectiveType||'')
    && 'IntersectionObserver' in window && 'WebGL2RenderingContext' in window){
  const watcher=new IntersectionObserver(items=>{
    if(items.some(e=>e.isIntersecting)){
      watcher.disconnect();inspect();
    }
  });
  watcher.observe($('.scanner'));
}
