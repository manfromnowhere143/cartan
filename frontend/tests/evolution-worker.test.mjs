import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHash, webcrypto } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
const source=readFileSync(new URL('../evolution/sw.js',import.meta.url),'utf8');
const origin='https://cartan.danielwahnich.dev';
const prefix='cartan-orbit:'+origin+'/:';
const good=createHash('sha256').update('ready').digest('hex');
function fixture(stale=false) {
  const stores=new Map([[prefix+'old',new Map()],['cartan-upgrade-lab:existing',new Map()]]);
  const listeners={};let active=false;
  const caches={
    keys:async()=>[...stores.keys()],delete:async key=>stores.delete(key),
    async open(key){
      if(!stores.has(key))stores.set(key,new Map());
      const store=stores.get(key);
      return {put:async(req,response)=>store.set(req.url,response),keys:async()=>[...store.keys()],
        match:async url=>store.get(url)?.clone()};
    }
  };
  const self={registration:{scope:origin+'/'},addEventListener:(name,fn)=>listeners[name]=fn,
    clients:{claim:async()=>{active=true}}};
  const files={'/':good,'/evolution/':good,'/evolution/study.mjs':good,'/research/':good};
  runInNewContext(source.replace('CARTAN_PUBLIC_REVISION','new').replace('CARTAN_PUBLIC_FILES',JSON.stringify(files)),
    {URL,self,Request,caches,Uint8Array,crypto:webcrypto,fetch:async req=>new Response(stale&&req.url.endsWith('.mjs')?'foreign':'ready')});
  const dispatch=(name,path='/',opts={})=>{
    let task;
    listeners[name]({request:{method:'GET',mode:'navigate',url:origin+path,headers:new Headers(),...opts},
      waitUntil:p=>task=p,respondWith:p=>task=p});
    return task;
  };
  return {stores,dispatch,claimed:()=>active};
}
test('a mixed revision fails installation and preserves the last working app',async()=>{
  const {stores,dispatch,claimed}=fixture(true);
  await assert.rejects(dispatch('install'),/incomplete/);
  assert.deepEqual([...stores.keys()],[prefix+'old','cartan-upgrade-lab:existing']);
  assert.equal(claimed(),false);
});
test('completed activation removes only its own obsolete cache',async()=>{
  const {stores,dispatch,claimed}=fixture();
  await dispatch('install');assert.equal(claimed(),false);
  await dispatch('activate');assert.equal(claimed(),true);
  assert.deepEqual([...stores.keys()],['cartan-upgrade-lab:existing',prefix+'new']);
  assert.equal(await (await dispatch('fetch','/evolution/?view=assembly&step=3')).text(),'ready');
  for(const path of ['/research/?part=module','/laboratory/upgrade/','/unknown','/photos.mp4'])
    assert.equal(dispatch('fetch',path),undefined);
  for(const opts of [{method:'POST'},{headers:new Headers({Range:'bytes=0-2'})},{url:'https://example.org/'}])
    assert.equal(dispatch('fetch','/',opts),undefined);
});
