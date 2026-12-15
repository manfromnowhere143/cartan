import {installFocusPresentation} from '../focus-presentation.mjs';
installFocusPresentation(document);

import {STEPS,MARKS,BUDGET,readState,stateURL} from './case-data.mjs';
import {connectModel} from './model.mjs';

const $=s=>document.querySelector(s), root=document.documentElement, sheet=$('#card');
const cards=[...document.querySelectorAll('[data-step]')], modes=[...document.querySelectorAll('[data-mode]')];
const evidence=$('#case-evidence'), comparison=$('#comparison'), copy=$('[data-copy]'), start=$('[data-next]'), evidenceLink=$('[data-evidence]');
const sheetTitle=$('#card-title'), body=$('#card-body'), record=$('#lab-record');
const canShow=typeof sheet.showModal==='function';
let state=readState(location.search), model, trigger, checkpoint=location.hash==='#assessment';
try{model=connectModel($('.scene'),announce,state.step);}catch(error){console.warn('CARTAN is using the static drawing.',error);}
const hero={prepare:'Can it upgrade and keep working?',exchange:'The exchange fits.',commission:'The upgrade might not.',abort:'Recovery has no margin.'};
// The locked readout is a summary. Complete context remains in the checkpoint card.
const summary={
 prepare:'An essential heat load stays active while processing pauses. The model allows 80 seconds.',
 exchange:'The stipulated swap leaves 20 seconds. The replacement is not yet commissioned.',
 commission:'Cooldown can put completion beyond the modeled buffer. Compare it with the abort branch.',
 abort:'The modeled restoration consumes the remaining 20 seconds. Physical recovery is untested.'
};
const next={prepare:'exchange',exchange:'commission',commission:'abort',abort:'prepare'};
const plain=e=>!e.metaKey&&!e.ctrlKey&&!e.altKey&&!e.shiftKey&&e.button===0;

function announce(message){$('#notice').textContent=message;}
function href(s){const u=stateURL(s,location.href);u.hash=''; return u.pathname+u.search;}
function metric(step,state){
 if(step.id!=='commission')return [step.reading,step.metric];
 return state.mode==='nominal'?[MARKS.completion.toFixed(2),'Nominal completion']:[MARKS.bounded.toFixed(2),'Completion bound (rounded)'];
}
function updateReading(){
 const step=STEPS.find(s=>s.id===state.step);
 const [number,label]=metric(step,state);
 const nominal=state.mode==='nominal';
 $('.scene').dataset.scene=step.id;model?.setStep(step.id);
 $('.reading').dataset.stage=step.id;root.dataset.mode=state.mode;
 $('#stage-label').textContent=step.number+' / '+step.label;
 $('#step-title').textContent=hero[step.id];
 $('#step-body').textContent=summary[step.id];
 $('#reading-number').textContent=number;$('#reading-unit').textContent=step.unit;$('#reading-label').textContent=label;
 $('#step-conclusion').textContent=(nominal&&step.id==='commission')?'Nominal completion fits; modeled abort has no reserve.':step.conclusion;
 $('#duration-completion').textContent=(nominal?MARKS.completion:MARKS.bounded).toFixed(2)+' s';
 $('#chart-note').textContent=nominal?'Nominal completion fits. Abort is at the 80 s limit.':'The modeled upper bound is about 89.04 s. Staying within the buffer limit is not established.';
 comparison.hidden=step.id!=='commission';
 $('#scene-name').textContent=step.scene;$('#scene-caption').textContent=step.sceneNote;
 start.href=href({...state,step:next[step.id],evidence:false});
 for(const a of cards){
  if(a.dataset.step===step.id)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');
  a.href=href({...state,step:a.dataset.step,evidence:false});
 }
 for(const b of modes)b.setAttribute('aria-pressed',String(b.dataset.mode===state.mode));
 if(!canShow)evidence.open=state.evidence;
 return step;
}
function render({sameCard=false}={}){
 const step=updateReading();
 if(!canShow)return;
 if(!state.evidence&&!checkpoint){
  if(sheet.open){sheet.close();record.append(evidence,comparison);trigger?.focus({preventScroll:true});}
  return;
 }
 if(!sameCard){
  record.append(evidence,comparison);
  body.replaceChildren();
  if(state.evidence){
   sheetTitle.textContent='What this model can tell us';evidence.open=true;body.append(evidence);
  }else{
   sheetTitle.textContent=step.title;
   const p=document.createElement('p');p.textContent=step.body;body.append(p);
   if(step.id==='commission')body.append(comparison);
   else{
    const m=document.createElement('p'), strong=document.createElement('strong');
    strong.textContent=step.reading+' '+step.unit+' · '+step.metric;m.append(strong);body.append(m);
   }
   const limit=document.createElement('p');limit.textContent=step.conclusion;
   const a=document.createElement('a');a.href=href({...state,step:next[step.id]});a.dataset.follow=next[step.id];a.className='card-action';
   a.textContent=({prepare:'Open Exchange',exchange:'Open Commission',commission:'Inspect the abort branch',abort:'Return to Prepare'})[step.id];
   body.append(limit,a);
  }
  if(!sheet.open)sheet.showModal();
  body.scrollTop=0;sheetTitle.focus({preventScroll:true});
 }
}
function change(s,open,{replace=false,sameCard=false}={}){
 const url=stateURL(s,location.href);url.hash=open?'assessment':'';
 if(url.href!==location.href)history[replace?'replaceState':'pushState'](null,'',url);
 state=s;checkpoint=open;render({sameCard});
}
function close(){
 change({...state,evidence:false},false,{replace:true});
}
for(const a of cards) a.addEventListener('click',e=>{
 if(!plain(e))return;
 e.preventDefault();trigger=a;
 change({...state,step:a.dataset.step,evidence:false},canShow);
});
start.addEventListener('click',e=>{
 if(!plain(e))return;
 e.preventDefault();trigger=start;change({...state,step:next[state.step],evidence:false},canShow);
});
evidenceLink.addEventListener('click',e=>{
 if(!plain(e)||!canShow)return;
 e.preventDefault();trigger=evidenceLink;change({...state,evidence:true},false);
});
body.addEventListener('click',e=>{
 const a=e.target.closest('[data-follow]');
 if(!a||!plain(e))return;
 e.preventDefault();const following=a.dataset.follow;trigger=cards.find(b=>b.dataset.step===following);
 change({...state,step:following,evidence:false},true,{replace:true});
});
for(const b of modes)b.addEventListener('click',()=>{
 change({...state,mode:b.dataset.mode},checkpoint,{replace:true,sameCard:true});
 announce(b.dataset.mode==='nominal'?'Nominal completion: 68.62 seconds. Abort: 80 seconds.':'Completion bound: about 89.04 seconds. Abort: 80 seconds. Within budget is not established.');
});
if(canShow){
 sheet.addEventListener('cancel',e=>{e.preventDefault();close();});$('#close').addEventListener('click',close);
 for(const a of [...cards,start,evidenceLink])a.setAttribute('aria-haspopup','dialog');
 root.dataset.ready='';
}
function restore(){state=readState(location.search);checkpoint=location.hash==='#assessment';render();}
window.addEventListener('popstate',restore);window.addEventListener('hashchange',restore);
if(window.isSecureContext&&navigator.clipboard?.writeText){
 copy.hidden=false;
 copy.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(location.href);copy.querySelector('span').textContent='Copied';announce('Checkpoint link copied.');setTimeout(()=>{copy.querySelector('span').textContent='Copy view';},1800);}
  catch{announce('Could not copy. The browser address is the checkpoint link.');}
 });
}
render();
