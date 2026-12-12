const sheet=document.getElementById('card');
if(typeof sheet.showModal==='function') {
 const record=document.getElementById('research-record');
 const body=document.getElementById('card-body');
 const title=document.getElementById('card-title');
 const labels={mission:'What still holds after a change?',findings:'What the studies show.', 'ground-test':'The first test is on the ground.', 'research-sources':'Read the research record.'};
 let moved=[], origin=null, trigger=null, added=null;
 function restore(){
  for(const [node,marker] of moved)marker.replaceWith(node);
  moved=[]; origin=null;
 }
 function sync(){
  const hash=location.hash.slice(1);
  const direct=hash==='eca-1'||hash==='eca-2';
  const id=direct?'findings':hash;
  if(!Object.hasOwn(labels,id)){
   if(sheet.open){sheet.close();restore();trigger?.focus({preventScroll:true});}
   return;
  }
  if(id!==origin){
   restore();
   const ids=id==='ground-test'?[id,'lab-title']:[id];
   for(const name of ids){
    const node=document.getElementById(name);
    const section=name==='lab-title'?node.closest('section'):node;
    const marker=document.createComment('Research record');
    section.replaceWith(marker);body.append(section);moved.push([section,marker]);
   }
   origin=id;title.textContent=labels[id];body.scrollTop=0;
  }
  if(!sheet.open)sheet.showModal();
  title.focus({preventScroll:true});
  if(direct)document.getElementById(hash).scrollIntoView({block:'start'});
 }
 function dismiss(){
  if(added===location.hash){added=null;history.back();}
  else{
   const url=new URL(location.href);url.hash='';
   history.replaceState(history.state,'',url);sync();
  }
 }
 for(const link of document.querySelectorAll('[data-card]')){
  link.setAttribute('aria-haspopup','dialog');
  link.addEventListener('click',event=>{
   if(event.defaultPrevented||event.button!==0||event.metaKey||event.altKey||event.shiftKey||event.ctrlKey)return;
   event.preventDefault();trigger=link;
   if(link.hash!==location.hash){history.pushState(null,'',link.hash);added=link.hash;}
   sync();
  });
 }
 sheet.addEventListener('cancel',event=>{event.preventDefault();dismiss();});
 document.getElementById('close').addEventListener('click',dismiss);
 window.addEventListener('popstate',sync);
 window.addEventListener('hashchange',sync);
 document.documentElement.dataset.ready='';
 record.setAttribute('aria-label','Research record');
 sync();
}
