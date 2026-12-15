import {installFocusPresentation} from '../focus-presentation.mjs';
installFocusPresentation(document);

// Native navigation remains available without this module. In particular, the
// browser owns history, direct study fragments and restoration from a lab.
const $=s=>document.querySelector(s);
const index=$('.index');
index.classList.add('tracking');
const links=Array.from(index.querySelectorAll('a'));
const chapters=links.map(a=>$(a.hash));
let current=-1, pending=false;
function follow(){
  pending=false;
  const docked=index.getBoundingClientRect().bottom<=0;
  index.classList.toggle('pinned',docked);
  const line=window.innerHeight*.46;
  let selected=chapters.findLastIndex(s=>s.getBoundingClientRect().top<=line);
  if(window.innerHeight+scrollY>=document.documentElement.scrollHeight-3)selected=chapters.length-1;
  if(selected===current)return;
  current=selected;
  links.forEach((a,i)=>{
    if(i===current)a.setAttribute('aria-current','location');
    else a.removeAttribute('aria-current');
  });
}
function track(){
  if(pending)return;
  pending=true;
  requestAnimationFrame(follow);
}
for(const name of ['scroll','resize','pageshow'])addEventListener(name,track,{passive:true});
for(const item of document.querySelectorAll('details'))item.addEventListener('toggle',track);
follow();

const reduced=matchMedia('(prefers-reduced-motion: reduce)');
if('IntersectionObserver' in window && !reduced.matches){
  const entrance=new IntersectionObserver(entries=>{
    for(const {isIntersecting,target} of entries)if(isIntersecting){
      target.classList.add('appearing');
      entrance.unobserve(target);
    }
  },{rootMargin:'0px 0px -4% 0px'});
  for(const node of document.querySelectorAll('#research-record figure,.bibliography'))entrance.observe(node);
}

const rig=$('.rig');
$('.choices').hidden=false;
for(const button of rig.querySelectorAll('button')){
  button.addEventListener('click',()=>{
    const path=button.dataset.route;
    if(rig.dataset.path===path)return;
    rig.dataset.path=path;
    for(const option of rig.querySelectorAll('button'))option.setAttribute('aria-pressed',String(option===button));
    $('.explanation').textContent=path==='shared'?
      'Heat can cross between cassettes through the shared plate.':
      'Both returns still depend on the capacity of one heat sink.';
    $('.rig-art').setAttribute('aria-label',path==='shared'?
      'Two computing cassettes on a shared baseplate connected to one heat sink':
      'Each cassette has a dedicated thermal path to the same heat sink');
  });
}

const share=$('#share');
let reset;
share.hidden=false;
share.addEventListener('click',async()=>{
  try{
    await navigator.clipboard.writeText(location.href);
    share.classList.add('copied');
    $('#share span').textContent='Copied';$('#feedback').textContent='Link copied';
    clearTimeout(reset);
    reset=setTimeout(()=>{
      share.classList.remove('copied');
      $('#share span').textContent='Copy link';$('#feedback').textContent='';
    },1800);
  }catch{window.prompt('Copy this research link',location.href)}
});
const film=$('#film'), cinema=$('#cinema'), video=cinema.querySelector('video');
if(typeof cinema.showModal==='function'){
  film.hidden=!navigator.onLine;
  film.addEventListener('click',()=>{
    cinema.showModal();
    video.src='/assets/cartan/cartan-hero-'+(innerWidth<650?'mobile-540p':'desktop-720p')+'.mp4';
    video.play().catch(()=>{ /* Native playback controls remain available. */ });
  });
  cinema.addEventListener('close',()=>{
    video.pause();video.removeAttribute('src');video.load();
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden)video.pause()});
}
// A failed illustration must not interrupt access to findings and sources.
import('./globe.mjs').then(m=>m.globe($('.atlas'))).catch(()=>{$('#rotate').hidden=true});

// Highlight only recorded endpoints. Keep all four values in the document
// simultaneously. Position and motion never supply a scientific reading.
const rows=Array.from(document.querySelectorAll('.measure'));
const dials=Array.from(document.querySelectorAll('.dial'));
const notes=[
  'The exchange leaves 20 seconds for the rest of the work.',
  'Nominal completion leaves 11.38 seconds in the buffer.',
  'The completion bound exceeds the buffer by 9.04 seconds.',
  'Abort and reconnection use the full buffer. No margin remains.'
];
function choose(items,initial,describe,group){
  let selected=initial;
  const controls=items.map((item,i)=>{
    const control=document.createElement('button');
    control.type='button';
    control.setAttribute('aria-label',item.innerText.trim().replace(/\s+/g,' '));
    control.setAttribute('aria-pressed',String(i===initial));
    control.className='select-reading';
    item.append(control);
    item.classList.toggle('selected',i===initial);
    control.addEventListener('click',()=>{
      if(i===selected)return;
      items[selected].classList.remove('selected');
      controls[selected].setAttribute('aria-pressed','false');
      item.classList.add('selected');
      control.setAttribute('aria-pressed','true');
      selected=i;
      describe(i);
      if(!reduced.matches)group.animate([{transform:'translateY(5px)',opacity:.5},{transform:'none',opacity:1}],
        {duration:320,easing:'cubic-bezier(.2,.72,.16,1)'});
    });
    return control;
  });
}
choose(rows,2,i=>{
  $('#pause-value').textContent=rows[i].querySelector('strong').textContent.split(' ')[0];
  $('#pause-note').textContent=notes[i];
},$('.instrument-readout'));
choose(dials,1,i=>{
  $('#temperature-note').textContent=i?'After refitting, the unchanged channel is 1.5 K above its limit.':
    'Before the change, the channel is 2.5 K below its limit.';
},$('#temperature-note'));
