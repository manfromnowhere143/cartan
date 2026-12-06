import {workspaceURL} from './workspace-state.mjs';

const DESTINATIONS={
 laboratory:['LABORATORY','How a spacecraft changes a module','Rotate the model, inspect a part, or separate the interfaces.','About the study'],
 question:['RESEARCH','What must be known after a change?','Repeated reconfiguration, physical architecture and evidence.','Read the question'],
 interruption:['STATE INSPECTION','One report. An unresolved state.','The object stays unchanged; the report does not establish its condition.','Inspect the record'],
 evidence:['EVIDENCE','Information before instrumentation.','RCA-1 is a conditional analytical study. The viewer remains illustrative.','Read the evidence'],
 comparison:['COMPARISONS','The simpler solution belongs in the test.','Compare competent recovery, operator assistance and simpler hardware.','Read the protocol'],
 sources:['SOURCES','Start with the work already done.','Published methods inform the question; they are not CARTAN results.','Read all sources'],
 vision:['VISION','Spacecraft that can change.','Maintenance, upgrades and reconfiguration—earned one tested step at a time.','Read the vision'],
};

/** One stage and one reading DOM. The URL owner supplies all persistent state. */
export function createWorkspaceShell({document:d=document,window:w=window,closePanel,openPanel}){
 const oldHeading=d.querySelector('#destination-title'),primary=d.createElement('h1');
 for(const attribute of oldHeading.attributes)primary.setAttribute(attribute.name,attribute.value);
 primary.textContent=oldHeading.textContent;oldHeading.replaceWith(primary);
 const $=s=>d.querySelector(s),shell=$('.interior-shell'),modal=$('#workspace-inspector'),body=$('#inspector-content');
 const title=$('#inspector-title'),heading=$('#destination-heading'),anchor=$('#route-anchor');
 const reading=new Map(),slots=new Map(),outside=new Map();
 let mounted=null,current=null,facts=null,missing=false,syncing=false,fallback=false;
 const slot=node=>{if(!slots.has(node)){const marker=d.createComment('CARTAN reading position');node.before(marker);slots.set(node,marker);}return slots.get(node);};
 const restore=node=>{const marker=slots.get(node);if(marker?.isConnected)marker.after(node);};
 const move=(node,target)=>{slot(node);target.append(node);};
 for(const surface of d.querySelectorAll('.interior-shell .surface')){
  const content=d.createElement('div');content.className='route-reading';
  content.append(...surface.childNodes);surface.append(content);reading.set(surface.dataset.view,content);
 }
 const field=d.createElement('div');field.className='workspace-field';field.id='workspace-field';heading.after(field);
 field.append($('#module-scene'),anchor);
 const controls=d.createElement('div');controls.className='stage-controls';controls.id='stage-controls';field.after(controls);
 const partSelector=$('.part-selector');controls.append(partSelector);
 const viewReading=d.createElement('div');viewReading.id='view-reading';viewReading.className='view-reading';viewReading.hidden=true;
 viewReading.setAttribute('role','group');viewReading.setAttribute('aria-label','Schematic view controls');controls.append(viewReading);
 viewReading.append($('.camera-controls'));
 $('#part-reading').append($('.scene-source'));
 const visionImage=reading.get('vision').querySelector('img');slot(visionImage);
 visionImage.addEventListener('error',()=>{visionImage.hidden=true;updateAnchor();});
 const back=$('#view-back');slot(back);
 const sourceLinks=[...reading.get('sources').querySelectorAll('.source-list a')].map(a=>({href:a.href,label:a.querySelector('span').textContent}));
 const comparisons=[...reading.get('comparison').querySelectorAll('tbody th')].map(n=>n.textContent);
 const el=(tag,text,className)=>{const n=d.createElement(tag);n.textContent=text;if(className)n.className=className;return n;};
 const link=(text,href)=>{const n=el('a',text,'anchor-link');n.href=href;return n;};
 function updateAnchor(){
  if(!current||current.view==='home')return;
  const view=current.view,content=$('#anchor-content'),kind=$('#anchor-kind'),name=$('#anchor-title'),next=$('#anchor-next');
  restore(visionImage);content.replaceChildren();next.hidden=false;
  const to=(view,extra={})=>workspaceURL({...current,view,panel:null,...extra});
  if(view==='question'){
   kind.textContent='CURRENT RESEARCH';name.textContent='Design the architecture and its evidence together.';
   content.append(el('p','RCA-1 asks which information a requirement needs after a change. Absolute inertia is not always necessary for motion decisions; physical-load decisions can require scale. The illustrated module remains a separate concept.'));
   content.append(link('RCA-1 results and limitations','https://github.com/manfromnowhere143/cartan/blob/b4b2b71897eb3b2ae059ae9a62cabb0020807bef/research/successor/rca1/README.md'));
   next.textContent='Inspect the paused transfer';next.href=to('interruption');
  }else if(view==='interruption'){
   kind.textContent=missing?'MISSING EVIDENCE':'SYNTHETIC FIXTURE / NOT EVIDENCE';
   name.textContent=facts?`${facts.variable}: ${facts.value}`:missing?'No verified record':'Verifying the pinned example…';
   if(facts){
    content.append(el('p',`${facts.validity} report · sampled ${facts.sampled} s, received ${facts.received} s · synthetic time`,'anchor-observation'));
    content.append(el('p','Authored host candidates','eyebrow'));
    const possibilities=el('p',facts.candidates.map(c=>c.host).join('  /  '),'anchor-possibilities');content.append(possibilities);
    content.append(el('p','Physical reachability is unverified. Retention and isolation remain undecidable from this report.'));
    content.append(link('Source: '+facts.source,'/vendor/cartan/v1/fixture.json'));
   }else content.append(el('p',missing?'The pinned bytes could not be verified. No candidate state is shown.':'No physical state is inferred while verification is pending.'));
   next.textContent='Follow the evidence';next.href=to('evidence',{from:'interruption'});
  }else if(view==='evidence'){
   kind.textContent='PINNED CONTRACT / V1';name.textContent='One authored example. No measured outcome.';
   content.append(el('p',facts?'Exact fixture bytes verified. This is a synthetic fixture, not a simulation run or physical test.':missing?'Fixture verification failed. No evidence result is loaded.':'Fixture verification is pending. No measured result is loaded.'));
   content.append(link('Read the exact fixture','/vendor/cartan/v1/fixture.json'));
   next.textContent='Return to the paused transfer';next.href=to('interruption');
  }else if(view==='comparison'){
   kind.textContent='PROPOSED COMPARISON / NO RESULTS';name.textContent='Competent alternatives, on equal terms.';
   const list=d.createElement('ol');list.className='anchor-baselines';for(const item of comparisons)list.append(el('li',item));content.append(list);
   next.textContent='Read the comparison conditions';next.href=workspaceURL({...current,panel:'reading'});
  }else if(view==='sources'){
   kind.textContent='SOURCE-REPORTED WORK';name.textContent='Methods with a traceable origin.';
   for(const item of sourceLinks.slice(0,2))content.append(link(item.label,item.href));
   content.append(el('p','Four primary sources. No independent replication or endorsement of CARTAN.'));
   next.textContent='Read all four sources and limits';next.href=workspaceURL({...current,panel:'reading'});
  }else if(view==='vision'){
   kind.textContent='GENERATED ASSEMBLY CONCEPT / UNVALIDATED';name.textContent='The longer horizon';
   content.append(visionImage.hidden?el('p','Assembly concept image unavailable. The research and vision remain readable.'):visionImage);
   next.textContent='Begin with the research';next.href=to('question');
  }
  anchor.hidden=view==='laboratory';
 }
 function unmount(){if(mounted){restore(mounted);mounted=null;}}
 function modalVisibility(open){
  syncing=true;
  if(open&&!modal.open){
   if(typeof modal.showModal==='function')modal.showModal();
   else{fallback=true;modal.setAttribute('open','');modal.setAttribute('aria-modal','true');for(const node of d.body.children)if(node!==modal){outside.set(node,node.inert);node.inert=true;}}
  }else if(!open&&modal.open){
   if(!fallback)modal.close();else modal.removeAttribute('open');
   for(const [node,inert]of outside)node.inert=inert;outside.clear();fallback=false;modal.removeAttribute('aria-modal');
  }
  syncing=false;
 }
 modal.addEventListener('cancel',e=>{e.preventDefault();closePanel();});
 modal.addEventListener('close',()=>{if(!syncing&&current?.panel&&current.panel!=='view')closePanel();});
 $('#inspector-close').addEventListener('click',closePanel);
 modal.addEventListener('keydown',e=>{
  if(e.key==='Escape'){e.preventDefault();e.stopPropagation();closePanel();}
  if(!fallback||e.key!=='Tab')return;
  const items=[...modal.querySelectorAll('button:not(:disabled),a[href],summary,[tabindex="0"]')].filter(n=>{
   const closed=n.closest('details:not([open])');
   return !n.closest('[hidden],[inert]')&&(!closed||n.closest('summary')?.parentElement===closed);
  });
  const first=items[0],last=items.at(-1);
  if(e.shiftKey&&(!items.includes(d.activeElement)||d.activeElement===first)){e.preventDefault();last?.focus();}
  else if(!e.shiftKey&&d.activeElement===last){e.preventDefault();first?.focus();}
 });
 // Older modal-less engines may also lack inert. Keep the fallback modal in
 // charge of input without adding a second visible or accessible interface.
 for(const type of ['pointerdown','click'])d.addEventListener(type,e=>{
  if(fallback&&modal.open&&!modal.contains(e.target)){e.preventDefault();e.stopImmediatePropagation();}
 },true);
 d.addEventListener('focusin',e=>{if(fallback&&modal.open&&!modal.contains(e.target))title.focus({preventScroll:true});});
 $('#workspace-view').addEventListener('click',()=>current?.panel==='view'?closePanel():openPanel('view'));
 $('#scene-annotation').addEventListener('click',()=>openPanel('part'));
 const lowPower=()=>{d.documentElement.dataset.lowPower=String(Boolean(w.navigator.connection?.saveData));};lowPower();
 w.navigator.connection?.addEventListener?.('change',lowPower);
 const sizeHeader=()=>{const height=$('.site-header').getBoundingClientRect().height;if(height>0)shell.style.setProperty('--shell-top',`${Math.ceil(height)+8}px`);};
 if(typeof w.ResizeObserver==='function')new w.ResizeObserver(sizeHeader).observe($('.site-header'));
 w.addEventListener('resize',sizeHeader);sizeHeader();
 return {
  modal,body,title,heading:$('#destination-title'),
  setFacts(next,failed=false){facts=next;missing=failed;updateAnchor();},
  sync(state){
   const changed=current?.view!==state.view||current?.panel!==state.panel||current?.part!==state.part;
   current=state;shell.dataset.destination=state.view;shell.dataset.panel=state.panel??'';
   heading.hidden=state.view==='home';
   const viewOpen=state.panel==='view';controls.hidden=state.view!=='laboratory'&&!viewOpen;
   partSelector.hidden=state.view!=='laboratory'||viewOpen;viewReading.hidden=!viewOpen;
   const viewButton=$('#workspace-view');viewButton.hidden=['home','vision'].includes(state.view);
   viewButton.textContent=viewOpen?'Done':'View';viewButton.setAttribute('aria-expanded',String(viewOpen));
   viewButton.setAttribute('aria-label',viewOpen?'Close view controls':'View controls');
   if(state.view!=='home'){
    const [kind,name,orientation,label]=DESTINATIONS[state.view];
    $('#destination-kicker').textContent='CARTAN / '+kind;$('#destination-title').textContent=name;$('#destination-orientation').textContent=orientation;
    $('#inspector-toggle').textContent=label;$('#inspector-toggle').setAttribute('aria-expanded',String(state.panel==='reading'));
    move(back,$('.destination-tools'));
   }else restore(back);
   updateAnchor();
   const content=state.panel==='part'?$('#part-reading'):state.panel==='interface'?$('#interface-detail'):state.panel==='reading'?reading.get(state.view):null;
   if(mounted!==content){unmount();if(content){move(content,body);mounted=content;}}
   title.textContent=state.panel==='part'?$('#component-title').textContent:state.panel==='interface'?'The interface relationship':DESTINATIONS[state.view]?.[3]??'Details';
   modalVisibility(Boolean(content));if(changed)body.scrollTop=0;
   return content?title:$('#destination-title');
  },
  activeFocus(){return modal.open?title:current?.panel==='view'?viewReading.querySelector('[data-camera][aria-pressed="true"]')??viewReading.querySelector('[data-camera]'):$('#destination-title');},
 };
}
