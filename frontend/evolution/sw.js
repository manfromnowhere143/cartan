// The release builder substitutes exact public response digests. No telemetry.
const REVISION = 'CARTAN_PUBLIC_REVISION';
const FILES = CARTAN_PUBLIC_FILES;
const SCOPE = new URL(self.registration.scope);
const PREFIX = 'cartan-orbit:' + SCOPE.href + ':';
const CACHE = PREFIX + REVISION;
const key = path => new URL(path, SCOPE).href;
const hex = buffer => Array.from(new Uint8Array(buffer),b=>b.toString(16).padStart(2,'0')).join('');

self.addEventListener('install',event=>{
  event.waitUntil((async()=>{
    const cache=await caches.open(CACHE);
    // A failed fetch or a deploy between requests leaves the last worker intact.
    try {
      const paths=Object.keys(FILES);
      const fill=async()=>{
        while(paths.length){
          const path=paths.shift();
          const request=new Request(key(path),{cache:'reload',credentials:'same-origin',redirect:'error',mode:'same-origin'});
          const response=await fetch(request);
          if(response.status!==200 || response.redirected)throw Error('Unavailable release file');
          const actual=hex(await crypto.subtle.digest('SHA-256',await response.clone().arrayBuffer()));
          if(actual!==FILES[path])throw Error('Release changed during installation');
          await cache.put(request,response);
        }
      };
      const state=await Promise.allSettled([fill(),fill(),fill()]);
      if(state.some(row=>row.status==='rejected') || (await cache.keys()).length!==Object.keys(FILES).length)
        throw Error('Installation incomplete');
    } catch(error) {
      await caches.delete(CACHE);
      throw error;
    }
  })());
});
self.addEventListener('activate',event=>{
  event.waitUntil((async()=>{
    for(const name of await caches.keys()){
      if(name.startsWith(PREFIX)&&name!==CACHE)await caches.delete(name);
    }
    await self.clients.claim();
  })());
});
self.addEventListener('fetch',event=>{
  const req=event.request;
  if(req.method!=='GET'||req.headers.has('Range'))return;
  const url=new URL(req.url);
  if(url.origin!==SCOPE.origin || !Object.hasOwn(FILES,url.pathname))return;
  if(req.mode==='navigate'){
    if(!['/','/evolution/','/research/'].includes(url.pathname))return;
    if(url.pathname==='/research/' && ['part','panel','camera','az','el','layout','render','notes'].some(p=>url.searchParams.has(p)))return;
  }else if(url.search||url.pathname.endsWith('/'))return;
  event.respondWith((async()=>{
    const cache=await caches.open(CACHE);
    return await cache.match(key(url.pathname)) || fetch(req);
  })());
});
