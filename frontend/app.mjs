import {SITE,pathFor,viewFromURL,linkedView,updateMetadata} from './routes.mjs';
import {workspaceFromURL,workspaceURL,parentState,inspectionFacts} from './workspace-state.mjs';
import {evidenceState} from './adapter.mjs';
import {loadPinnedV1, formatV1, CONTRACT_COMMIT} from './contract-adapter.mjs';

import {createHeroController,heroSourceFor} from './hero-controller.mjs';
import {installFocusPresentation} from './focus-presentation.mjs';
import {installTheme} from './theme.mjs';
import {createWorkspaceShell} from './workspace-shell.mjs';

// Capture actual input before native dialog autofocus or application focus moves.
installFocusPresentation(document);
installTheme();
// The application owns entry restoration; native and application scrolling must not compete.
history.scrollRestoration='manual';

const $ = selector => document.querySelector(selector);
const components = {
  module: ['A replaceable unit', 'A prepared power or electronics cartridge is the candidate study object. Its function is provisional; its geometry is not an engineering specification.', 'Prepared removable cartridge', 'Mass and dimensions not established'],
  retention: ['A load-bearing attachment', 'A latch report and actual retention are different things. The study must define what constitutes a secure hold and how an independent reference can observe it.', 'Host retention, including partial capture', 'Load limits and reference sensing not established'],
  isolation: ['More than a power command', 'Source isolation, connection integrity and stored energy need separate definitions. An acknowledgement does not establish that a circuit is electrically safe.', 'Source isolation and residual energy', 'Voltage, current and energy limits not established'],
  support: ['An independent holding path', 'A transfer support is distinct from the host latch. A later physical fixture needs reviewed containment and independent observation of the holding state.', 'Module held during exchange', 'Support capacity and grasp geometry not established'],
};
function renderSelection(state) {
  const [title,description,definition,measurement]=components[state.part];
  for(const button of document.querySelectorAll('[data-component]')) {
    button.id='part-'+button.dataset.component;
    button.setAttribute('aria-pressed',String(state.selected&&button.dataset.component===state.part));
  }
  for(const group of document.querySelectorAll('[data-geometry]')) group.classList.toggle('selected',group.dataset.geometry===state.part);
  $('#component-id').textContent='EXPLANATORY SCHEMATIC / '+state.part.toUpperCase();
  $('#component-title').textContent=title;$('#component-description').textContent=description;
  $('#component-definition').textContent=definition;$('#component-measurement').textContent=measurement;
  $('#interface-detail').hidden=state.panel!=='interface';
  $('#interface-open').hidden=state.panel==='interface';
  $('#interface-description').textContent=state.part==='isolation'
    ? 'This relationship diagram does not specify a circuit. Source isolation, connector state and residual energy need separate evidence. A voltage readback alone is not proof of isolation.'
    : state.part==='support'
    ? 'The independent transfer support and the host are distinct holding relationships. Neither its capacity nor the way it grasps the module is established by this diagram.'
    : 'A report of capture does not establish a load-bearing attachment. Latch geometry, engagement depth and retention limits remain unknown.';
  for(const [id,next] of [
    ['interface-open',{...state,view:'laboratory',panel:'interface',selected:true}],
    ['interface-close',{...state,view:'laboratory',panel:'part',selected:true}],
    ['inspect-transfer',{...state,view:'interruption',panel:null}],
    ['inspect-evidence',{...state,view:'evidence',panel:null,from:'interruption'}],
    ['return-transfer',{...state,view:'interruption',panel:null}],
  ])$('#'+id).href=workspaceURL(next);
  for(const link of document.querySelectorAll('.instrument-rail a')){
    const view=linkedView(new URL(link.href));
    link.href=workspaceURL({...state,view,panel:null,from:view==='evidence'&&state.view==='interruption'?'interruption':null});
    if(state.view===view)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current');
  }
  const contextual=new Set(['interface-open','interface-close','inspect-transfer','inspect-evidence','return-transfer']);
  for(const link of document.querySelectorAll('.site-header nav a,.route-reading a[href],.edition')){
    if(contextual.has(link.id))continue;
    const url=new URL(link.href);if(url.origin!==location.origin||url.hash)continue;
    const view=linkedView(url);if(!view||view==='home')continue;
    link.href=workspaceURL({...state,view,panel:null,
      from:['evidence','comparison','sources'].includes(view)&&(state.view==='interruption'||state.from==='interruption')?'interruption':null});
  }
  for(const button of document.querySelectorAll('[data-camera]'))button.setAttribute('aria-pressed',String(state.az===undefined&&state.el===undefined&&button.dataset.camera===(state.camera??'overview')));
  $('#diagram-layout').setAttribute('aria-pressed',String(state.layout==='separated'));
  $('#diagram-layout').textContent='Separate relationships';
  $('#drawing-mode').setAttribute('aria-pressed',String(state.render==='drawing'));
  $('#drawing-mode').textContent='Drawing view';
  $('#inspector-toggle').setAttribute('aria-controls','workspace-inspector');
  const functionName={module:'Module envelope',retention:'Host retention',isolation:'Electrical boundary',support:'Transfer support'}[state.part];
  const functionNote={module:'A removable unit; its internal equipment is undefined.',retention:'Attachment to the host; no latch design is established.',isolation:'Connection and isolation require separate evidence.',support:'A separate holding relationship during exchange.'}[state.part];
  const note=document.createElement('span');note.textContent=functionNote;
  $('#scene-function').replaceChildren(document.createTextNode(functionName),note);
  $('#annotation-name').textContent=functionName;
  $('#annotation-fact').textContent=functionNote;
  $('#scene-annotation').hidden=!(state.view==='laboratory'&&state.selected);
  if($('#scene-annotation').hidden)$('#annotation-leader').setAttribute('hidden','');
  $('.scene-caption span').textContent=state.layout==='separated'?'Diagram separation, not a physical operation. Geometry unverified.':'Not to scale. Geometry and physical reachability unverified.';
  const [recordTitle,recordDescription]=evidenceState(state.record);
  for(const button of document.querySelectorAll('[data-evidence]')) {
    button.id='record-'+button.dataset.evidence;
    button.setAttribute('aria-pressed',String(button.dataset.evidence===state.record));
  }
  $('#evidence-kind').textContent=state.record==='inconclusive'?'PRESENTATION EXAMPLE / NOT A RESULT':state.record==='planned'?'PLAN / NO OUTCOME CLAIM':'NO RECORD LOADED';
  $('#evidence-state').textContent=recordTitle;$('#evidence-description').textContent=recordDescription;
}
function selectPart(part){
  if(currentState.view==='laboratory'&&currentState.selected&&currentState.part===part){openPanel('part');return;}
  navigate({...currentState,view:'laboratory',part,selected:true,panel:null},{focus:false});
}
for(const button of document.querySelectorAll('[data-component]'))button.addEventListener('click',()=>selectPart(button.dataset.component));
for(const button of document.querySelectorAll('[data-evidence]'))button.addEventListener('click',()=>{
  navigate({...currentState,record:button.dataset.evidence},{focus:false});
});
for(const button of document.querySelectorAll('[data-camera]'))button.addEventListener('click',()=>navigate({...currentState,camera:button.dataset.camera,az:undefined,el:undefined},{focus:false}));
$('#diagram-layout').addEventListener('click',()=>navigate({...currentState,layout:currentState.layout==='separated'?undefined:'separated'},{focus:false}));
$('#drawing-mode').addEventListener('click',()=>navigate({...currentState,render:currentState.render==='drawing'?undefined:'drawing'},{focus:false}));
$('#inspector-toggle').addEventListener('click',()=>openPanel('reading'));

let fixtureRequest;
function ensureFixture(){return fixtureRequest??=loadFixture();}
async function loadFixture() {
  try {
    const projection=await loadPinnedV1();
    const {bundle,run,truth,observation,command,belief}=projection;
    const facts=inspectionFacts(projection);
    workspace.setFacts(facts);
    $('#observation-source').textContent=`Source: ${facts.source} / run ${run.id}. Sampled ${facts.sampled} s; received ${facts.received} s; epoch ${facts.epoch}. All times synthetic.`;
    $('#candidate-list').replaceChildren(...facts.candidates.map((candidate,index)=>{
      const item=document.createElement('div');item.className='candidate-state';
      const label=document.createElement('p');label.className='eyebrow';label.textContent='POSSIBILITY '+(index+1);
      const title=document.createElement('h3');title.textContent=candidate.host;
      const note=document.createElement('p');note.textContent='Host retention in the authored fixture';
      item.append(label,title,note);return item;
    }));
    $('#possible-states').hidden=false;
    $('#fixture-state').textContent = run.display_notice;
    $('#receipt-verification').textContent='Exact fixture bytes verified in this browser. Synthetic fixture — not evidence.';
    $('#example-command').textContent = `${command.name} · illustrative, not executed`;
    $('#example-observation').textContent = `${observation.variable}: ${formatV1(observation.reading)} · ${observation.validity}`;
    $('#example-truth').textContent = `Host: ${truth.state.host} · author-assigned fixture truth`;
    $('#example-belief').textContent = `Possible host states: ${belief.candidates.map(c=>c.host).join(' or ')}. ${belief.status} within the fixture.`;
    $('#truth-description').textContent='Authored fixture state, not measured';
    $('#fixture-banner').textContent=run.display_notice;
    for (const [name,value] of [
      ['Run ID',run.id],['Schema',run.schema_version],['Source commit',CONTRACT_COMMIT],
      ['Model',run.model_version],['Controller',run.controller_version],['Scenario',run.scenario_id],
      ['Mode / evidence',`${run.mode} / ${run.evidence_scope}`],['Synthetic start',run.started_at],
      ['Synthetic end',run.ended_at],['Seed',formatV1(run.seed)],
      ['Units',JSON.stringify(run.units)],['Observation time',`sampled ${observation.sampled_at_s} s; received ${observation.received_at_s} s; epoch ${observation.epoch}`],
      ...run.input_hashes.map(h=>['Input SHA-256',`${h.path}: ${h.sha256}`]),
      ...run.configuration_hashes.map(h=>['Configuration SHA-256',`${h.path}: ${h.sha256}`]),
      ...Object.entries(run.outcomes).map(([key,value])=>[key,formatV1(value)]),
      ...run.provenance.map(p=>['Source reference',`${p.source_id}: ${p.location}`]),
      ...run.limitations.map(value=>['Limitation',value]),
      ...bundle.assets.map(a=>['Geometry asset',`${a.id}: ${a.availability}; rights ${a.rights.status}; approval ${a.approval}`]),
      ...bundle.claims.map(c=>['Claim',`${c.id} / ${c.status}: ${c.assertion} ${c.limitations.join(' ')}`]),
      ...bundle.components.map(c=>['Component',`${c.id}: ${c.name}; ${c.function}; ${c.state_status}. ${c.parameters.map(p=>p.name+': '+formatV1(p.quantity)).join('; ')}`]),
    ]) {
      const row=document.createElement('div'), term=document.createElement('dt'), detail=document.createElement('dd');
      term.textContent=name; detail.textContent=value; row.append(term,detail); $('#fixture-details').append(row);
    }
  } catch {
    workspace.setFacts(null,true);
    $('#fixture-state').textContent = 'Engineering fixture unavailable, incompatible or changed. The static explanation remains a UI illustration; no record was loaded.';
    $('#fixture-banner').textContent='MISSING EVIDENCE / CONTRACT UNAVAILABLE';
    $('#possible-states').hidden=true;
    $('#example-observation').textContent='Unavailable';
    $('#observation-source').textContent='Pinned bytes could not be verified. No candidate states are shown.';
    $('#receipt-verification').textContent='Fixture unavailable or changed. Browser verification failed; no result is loaded.';
  }
}
// The fixture is requested only when an inspection/evidence view is entered.

const hero = $('#hero-video'), dialog = $('#film-dialog'), film = $('#film-video');
const motionButton=$('#motion-toggle'), motionPreference=matchMedia('(prefers-reduced-motion: reduce)');
const connection=navigator.connection;
const heroSection=$('.hero'), heroStatus=$('#hero-status');
let inView=false, activeHero=viewFromURL(location)==='home', filmTrigger=null;
const heroMedia=createHeroController({
  video:hero,
  source:heroSourceFor,
  policy:()=>({
    width:innerWidth,effectiveType:connection?.effectiveType,
    reducedMotion:motionPreference.matches,saveData:Boolean(connection?.saveData),
    visible:!document.hidden,inView:inView&&activeHero,filmOpen:dialog.open,
    autoplayDenied:typeof navigator.getAutoplayPolicy==='function'&&navigator.getAutoplayPolicy(hero)==='disallowed',
  }),
  render:({phase,reason,hasFrame})=>{
    heroSection.dataset.playback=phase;
    hero.classList.toggle('playing',hasFrame);
    const staticView=phase==='static';
    motionButton.hidden=staticView;
    const playing=phase==='playing'||phase==='loading';
    const label=playing ? 'Pause background motion' : phase==='ended' ? 'Replay background motion' : 'Play background motion';
    motionButton.querySelector('.control-label').textContent=playing ? 'Pause motion' : phase==='ended' ? 'Replay motion' : 'Play motion';
    motionButton.querySelector('path').setAttribute('d',playing ? 'M8 5v14M16 5v14' : phase==='ended' ? 'M5 9a8 8 0 1 1-1 7M5 3v6h6' : 'm8 5 11 7-11 7Z');
    motionButton.setAttribute('aria-label',label);
    heroStatus.textContent=staticView ? 'Static concept image.' : phase==='ended' ? 'Background motion paused at the end.' : phase==='blocked' ? 'Background motion unavailable. Concept still shown.' : phase==='paused' ? 'Background motion paused.' : '';
    if(reason==='reduced-motion') document.getAnimations().forEach(animation=>animation.cancel());
  },
});
motionButton.addEventListener('click',()=>heroMedia.toggle());
motionPreference.addEventListener('change',()=>heroMedia.sync());
connection?.addEventListener?.('change',()=>heroMedia.sync());
window.addEventListener('resize',()=>heroMedia.sync());
if('ResizeObserver' in window) new ResizeObserver(()=>heroMedia.sync()).observe(heroSection);
if('IntersectionObserver' in window) {
  new IntersectionObserver(entries=>{
    inView=entries.some(entry=>entry.isIntersecting&&entry.intersectionRatio>0.1);
    heroMedia.sync();
  },{threshold:[0,0.1]}).observe($('.hero-picture'));
} else {inView=true;}
document.addEventListener('visibilitychange',()=>{
  heroMedia.sync();
  if(document.hidden) film.pause();
});
window.addEventListener('pagehide',()=>{heroMedia.suspend();film.pause();});
window.addEventListener('pageshow',()=>heroMedia.sync());

const filmSource='/assets/cartan/CARTAN-Built-to-Change-Revised-Silent-21s-1080p.mp4';
for(const button of document.querySelectorAll('.film-open')) {
  button.hidden=false;
  button.addEventListener('click',()=>{
    filmTrigger=button;
    if(typeof dialog.showModal!=='function') {location.href=filmSource;return;}
    dialog.showModal();heroMedia.sync();$('#film-close').focus({preventScroll:true});
    film.muted=true;film.autoplay=false;film.src=filmSource;
    $('#film-status').textContent='Paused. Use Play to watch the silent concept film.';
  });
}
$('#film-close').addEventListener('click',()=>dialog.close());
dialog.addEventListener('close',()=>{film.pause();film.removeAttribute('src');film.load();filmTrigger?.focus({preventScroll:true});heroMedia.sync();});
film.addEventListener('play',()=>{$('#film-status').textContent='';});
film.addEventListener('error',()=>{if(film.hasAttribute('src')) $('#film-status').textContent='Film unavailable. The poster and visual description remain available.';});
for (const img of document.images) {
  const handle=()=>{
    img.hidden=true;
    if (img.id==='hero-poster') $('#hero-caption').firstChild.textContent='Concept artwork pending · static composition ';
    else if (img.closest('.brand')) $('.brand-fallback').hidden=false;
    else if (img.closest('.study-art')) $('.study-art p').textContent='Concept artwork unavailable. The component descriptions remain available.';
  };
  img.addEventListener('error',handle);
  if (img.complete && img.naturalWidth===0) handle();
}

// One document, one persistent scene, one URL-derived selection.
const surfaces = new Map([...document.querySelectorAll('.surface')].map(node=>[node.dataset.view,node]));
const routes = {
  home:{label:'SPACE SYSTEMS RESEARCH',section:null},
  question:{label:'RESEARCH / THE QUESTION',section:'question'},
  laboratory:{label:'LABORATORY / COMPONENTS',section:'laboratory'},
  interruption:{label:'LABORATORY / STATE INSPECTION',section:'laboratory'},
  evidence:{label:'RESEARCH / EVIDENCE',section:'evidence'},
  comparison:{label:'RESEARCH / COMPARISON',section:'evidence'},
  sources:{label:'RESEARCH / PRIMARY SOURCES',section:'question'},
  vision:{label:'LONG-TERM CONCEPT',section:null},
};
let currentState=workspaceFromURL(new URL(location.href));
const workspace=createWorkspaceShell({closePanel,openPanel});
let spatialScene=null,spatialLoad=null;
function updateSpatial(animate=false){
  if(['home','vision'].includes(currentState.view)){spatialScene?.suspend();return;}
  if(spatialScene){spatialScene.update(currentState,{animate});return;}
  const root=$('#module-scene');
  if(!spatialLoad)spatialLoad=import('./spatial-scene.mjs').then(({mountSpatialScene})=>{
    if(!root.isConnected)return;
    spatialScene=mountSpatialScene({root,select:selectPart,commit:(patch,options={})=>navigate({...currentState,...patch},{focus:false,...options})});
    spatialScene.update(currentState);
  }).catch(()=>{
    root.dataset.renderer='static';
    for(const button of document.querySelectorAll('.camera-controls button'))button.disabled=true;
    $('.camera-controls').hidden=true;
    root.querySelector('#spatial-viewport').tabIndex=-1;
    root.querySelector('#spatial-status').classList.remove('sr-only');
    root.querySelector('#spatial-status').textContent='Static schematic. Spatial controls are unavailable; function selection and evidence remain available.';
  });
}
window.addEventListener('pagehide',()=>spatialScene?.suspend());
window.addEventListener('pageshow',()=>{updateSpatial();if(currentState.view!=='home')window.scrollTo({top:0,left:0,behavior:'instant'});});
// Stable ids let history restore the actual control rather than a guessed heading.
for(const [index,node] of [...document.querySelectorAll('a,button,summary')].entries())if(!node.id)node.id='control-'+index;

function rememberEntry() {
  history.replaceState({...history.state,cartanFocus:document.activeElement?.id,cartanScroll:currentState.view==='home'?window.scrollY:0,cartanReading:workspace.body.scrollTop},'',location.href);
}
let hasShown=false;
function showState(state,{focus=true,focusTarget=null,restore=null}={}) {
  const previous=currentState;currentState=state;
  const view=state.view;activeHero=view==='home';
  if(!activeHero)heroMedia.sync();
  document.documentElement.dataset.view=view;
  for(const [name,node] of surfaces) {
    const active=name===view;
    node.classList.toggle('active',active);node.hidden=!active;node.inert=!active;
  }
  $('.interior-shell').hidden=view==='home';
  $('#module-scene').hidden=view==='home'||view==='vision';
  renderSelection(state);
  workspace.sync(state);
  const heading=view==='home'?surfaces.get('home').querySelector('h1,h2'):workspace.activeFocus();
  updateSpatial(previous.camera!==state.camera||previous.az!==state.az||previous.el!==state.el);
  heroMedia.sync();
  if(view==='interruption'||view==='evidence')void ensureFixture();
  for(const link of document.querySelectorAll('.site-header nav a')) {
    if(routes[view].section&&linkedView(new URL(link.href))===routes[view].section)link.setAttribute('aria-current','page');
    else link.removeAttribute('aria-current');
  }
  const parent=parentState(state),back=$('#view-back');
  back.hidden=view==='home';back.href=workspaceURL(parent);
  back.querySelector('.control-label').textContent=parent.view==='home'?'Overview':parent.view==='laboratory'?'Laboratory':parent.view==='interruption'?'Paused transfer':parent.view==='question'?'Research':'Evidence';
  $('#view-context').textContent=routes[view].label;
  updateMetadata(view);
  const restoreNode=restore?.cartanFocus?document.getElementById(restore.cartanFocus):null;
  const requested=focusTarget?document.getElementById(focusTarget):null;
  const eligible=node=>node&&!node.closest('.interior-shell .surface')&&!node.closest('[hidden],[inert]')&&(!workspace.modal.open||workspace.modal.contains(node))&&!node.closest('dialog:not([open])');
  if(focus||((workspace.modal.open||state.panel==='view')&&!hasShown)) {
    const target=eligible(restoreNode)?restoreNode:eligible(requested)?requested:workspace.modal.open?workspace.title:heading;
    if(/^H[1-6]$/.test(target.tagName))target.tabIndex=-1;
    target.focus({preventScroll:true});
  }
  // Never reveal an interior destination by scrolling past its object. Reading
  // scroll belongs only to the inspector; extreme-zoom document reflow is manual.
  if(restore||previous.view!==view||!hasShown)window.scrollTo({top:view==='home'?(restore?.cartanScroll??0):0,left:0,behavior:'instant'});
  if(restore)workspace.body.scrollTop=restore.cartanReading??0;
  hasShown=true;
}
let pendingDismiss=false,queuedNavigation=null;
function openPanel(panel){navigate({...currentState,panel});}
function closePanel(){
  if(!currentState.panel||pendingDismiss)return;
  if(history.state?.cartanPanelParent){
    rememberEntry();pendingDismiss={carry:Object.fromEntries(['camera','az','el','layout','render','record'].map(key=>[key,currentState[key]]))};history.back();
  }
  else navigate({...currentState,panel:null},{replace:true,focusTarget:currentState.panel==='part'||currentState.panel==='interface'?'part-'+currentState.part:currentState.panel==='view'?'workspace-view':'inspector-toggle'});
}
function navigate(next,options={}) {
  if(!routes[next.view])return;
  if(pendingDismiss){queuedNavigation={next,options};return;}
  if(currentState.panel&&next.panel===currentState.panel&&next.view===currentState.view)options={...options,replace:true};
  const url=workspaceURL(next);
  if(url!==location.pathname+location.search||location.hash) {
    const parent=location.pathname+location.search;rememberEntry();
    if(options.replace)history.replaceState(history.state,'',url);
    else history.pushState(next.panel&&next.view===currentState.view?{cartanPanelParent:parent}:{},'',url);
  }
  showState(workspaceFromURL(new URL(location.href)),options);
}
document.addEventListener('click',event=>{
  if(event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
  const link=event.target.closest('a[href]');
  if(!link||link.target||link.hasAttribute('download'))return;
  const url=new URL(link.href);if(url.origin!==location.origin)return;
  const view=linkedView(url);if(!routes[view])return;
  event.preventDefault();
  const next=workspaceFromURL(url);
  if(['comparison','sources'].includes(view)&&currentState.from==='interruption') {
    next.from=currentState.from;next.part=currentState.part;
  }
  if(link.id==='interface-close'){closePanel();return;}
  const returnTarget=link.id==='return-transfer'?'anchor-next':null;
  navigate(next,{focusTarget:returnTarget});
});
window.addEventListener('popstate',()=>{
  const closing=pendingDismiss;pendingDismiss=false;
  const next=workspaceFromURL(new URL(location.href));
  if(closing){Object.assign(next,closing.carry);history.replaceState(history.state,'',workspaceURL(next));}
  showState(next,{restore:history.state??{}});
  const queued=queuedNavigation;queuedNavigation=null;if(queued)navigate(queued.next,queued.options);
});
window.addEventListener('hashchange',()=>{
  if(location.hash!=='#top'&&!Object.hasOwn(SITE.pages,location.hash.slice(1)))return;
  const state=workspaceFromURL(new URL(location.href));
  history.replaceState({},'',workspaceURL(state));showState(state);
});
document.addEventListener('keydown',event=>{
  if(event.defaultPrevented||event.key!=='Escape'||dialog.open||currentState.view==='home')return;
  if(event.target.closest?.('input,textarea,select,[contenteditable="true"]'))return;
  event.preventDefault();
  if(currentState.panel){closePanel();return;}
  const targets={interruption:'inspect-transfer',evidence:'inspect-evidence',comparison:'evidence-title',sources:'question-title'};
  const focusTarget=currentState.selected&&currentState.view==='laboratory'?'part-'+currentState.part:targets[currentState.view]??null;
  navigate(parentState(currentState),{focusTarget});
});
workspace.body.addEventListener('scroll',()=>{if(currentState.panel&&!pendingDismiss)rememberEntry();},{passive:true});
document.documentElement.classList.add('has-router');
document.documentElement.classList.add('has-interaction','has-workspace');
if(location.hash==='#top'||Object.hasOwn(SITE.pages,location.hash.slice(1)))history.replaceState({},'',workspaceURL(currentState));
showState(currentState,{focus:false});
