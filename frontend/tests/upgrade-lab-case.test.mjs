import { test } from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {BUDGET,MARKS,REVISION,STEPS,readState,stateURL} from '../upgrade-lab/case-data.mjs';
const result = JSON.parse(readFileSync(new URL('../../research/successor/eca2/results.json',import.meta.url)));
const html=readFileSync(new URL('../upgrade-lab/index.html',import.meta.url),'utf8');
test('the published numbers have a stable source and match the selected ECA-2 row',()=>{
  const row=result.alternatives.find(x=>x.nominal.service_conductance_lower_W_per_K===0.4);
  assert.ok(row);
  assert.equal(MARKS.nominal,Number(row.nominal.worst_paused_seconds.toFixed(2)));
  assert.equal(MARKS.bounded,Number(row.uncertainty_enclosure.worst_paused_seconds.toFixed(2)));
  assert.equal(BUDGET,row.nominal.pause_limit_seconds);
  assert.equal(MARKS.exchange,result.nominal_inputs.exchange_seconds);
  assert.equal(MARKS.abort,row.nominal.abort_seconds_total);
  assert.equal(MARKS.abort,row.uncertainty_enclosure.abort_seconds_total);
  assert.equal(MARKS.completion,Number(row.nominal.completion_seconds.toFixed(2)));
  assert.equal(MARKS.bounded,Number(row.uncertainty_enclosure.completion_seconds.toFixed(2)));
  assert.deepEqual(row.uncertainty_enclosure.limits,{buffer:false,energy:true,thermal:true});
  assert.equal(row.uncertainty_enclosure.assessment,'unresolved');
  assert.ok(html.includes('/blob/'+REVISION+'/research/successor/eca2/results.json'));
});
test('unknown checkpoint values fall back, and full checkpoint URLs round-trip',()=>{
  assert.deepEqual(readState('?step=invalid&mode=not-a-mode&bogus=1'),{step:'prepare',mode:'bounded',evidence:false});
  const start='https://example.com/laboratory/upgrade/?step=exchange&tracking=x';
  for(const {id:step} of STEPS)for(const mode of ['bounded','nominal'])for(const evidence of [true,false]){
    const state={step,mode,evidence};
    const u=stateURL(state,start);
    assert.deepEqual(readState(u.search),state);
    assert.equal(u.pathname,'/laboratory/upgrade/');
    assert.equal(u.searchParams.get('tracking'),'x');
  }
});
test('links, source class, no-script story and schematic survive without graphics',()=>{
  for(const {id} of STEPS) assert.ok(html.includes('data-step="'+id+'"'));
  assert.match(html, /<noscript>[\s\S]*89\.04[\s\S]*<\/noscript>/);
  assert.match(html, /<svg[\s\S]*not measured geometry/);
  assert.match(html, /<meta name="robots" content="noindex,nofollow">/);
  assert.doesNotMatch(html, /<canvas|<iframe|<video/);
});
