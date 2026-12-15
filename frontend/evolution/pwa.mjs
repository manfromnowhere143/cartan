// Installing an offline copy is optional. Never block navigation or a study.
const film=document.querySelector('#film');
const status=document.querySelector('#offline');
function connection(){
  if(film)film.hidden=!navigator.onLine;
  if(status)status.hidden=navigator.onLine;
}
connection();
addEventListener('online',connection);
addEventListener('offline',connection);
const install=document.querySelector('#install');
if(install){
  let offer;
  addEventListener('beforeinstallprompt',event=>{
    event.preventDefault();
    offer=event;
    if(!matchMedia('(display-mode: standalone)').matches)install.hidden=false;
  });
  install.addEventListener('click',async()=>{
    const current=offer;
    offer=null;install.hidden=true;
    if(current)await current.prompt().catch(()=>{});
  });
  addEventListener('appinstalled',()=>{offer=null;install.hidden=true});
}
if(isSecureContext && 'serviceWorker' in navigator && /^https?:$/.test(location.protocol)
    && !navigator.connection?.saveData && !/^(slow-)?2g$/.test(navigator.connection?.effectiveType||'')){
  const start=async()=>{
    try{
      const registration=await navigator.serviceWorker.register('/cartan-sw.js',{scope:'/',updateViaCache:'none'});
      const update=()=>{
        if(registration.waiting&&navigator.serviceWorker.controller){
          const message=document.querySelector('#new-version');
          if(message)message.hidden=false;
        }
      };
      const watch=()=>registration.installing?.addEventListener('statechange',update);
      registration.addEventListener('updatefound',watch);
      watch();update();
    }catch{ /* A blocked storage policy leaves the online experience intact. */ }
  };
  if(document.readyState==='complete')start();
  else addEventListener('load',start,{once:true});
}
