// Models inherited scroll and explicit app scroll calls; not a browser layout test.
import test from 'node:test';
import assert from 'node:assert/strict';
import {fixture} from './interior-dom-fixture.mjs';
const wait=()=>new Promise(r=>setTimeout(r,40));
test('direct laboratory entry normalizes inherited page scroll',async()=>{
 const f=await fixture({url:'/laboratory/',initialScroll:420});
 try{assert.equal(f.w.scrollY,0);assert.equal(f.w.history.scrollRestoration,'manual');}finally{await f.close();}
});
test('opening to laboratory never scrolls to the article below the object',async()=>{
 const f=await fixture();
 try{f.click(f.d.querySelector('.home-nav a[href="/laboratory/"]'));assert.equal(f.w.scrollY,0);assert.equal(f.scrolls.filter(s=>s.kind==='into').length,0);}finally{await f.close();}
});
test('Back cannot restore a legacy halfway-down interior document offset',async()=>{
 const f=await fixture({url:'/laboratory/'});
 try{
  f.w.history.replaceState({cartanScroll:420},'',f.w.location.href);
  f.w.history.pushState({},'','/research/');
  f.w.dispatchEvent(new f.w.PopStateEvent('popstate',{state:{}}));
  f.w.history.back();await wait();assert.equal(f.w.location.pathname,'/laboratory/');assert.equal(f.w.scrollY,0);
 }finally{await f.close();}
});
