import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {coast} from '../research-page/land.mjs';
const text=relative=>readFileSync(new URL(relative,import.meta.url),'utf8');
const html=text('../research-page/index.html'), css=text('../research-page/study.css');
const study=n=>JSON.parse(text('../../research/successor/eca'+n+'/results.json'));

test('The Research article retains native fragments, disclosures and the original study links',()=>{
  const ids=Array.from(html.matchAll(/\bid="(.+?)"/g),m=>m[1]);
  assert.equal(new Set(ids).size,ids.length);
  for(const id of ['title','mission','findings','eca-2','eca-1','ground-test','research-sources','research-record'])assert.ok(ids.includes(id));
  for(const [,fragment] of html.matchAll(/href="#([^"]+)"/g))assert.ok(ids.includes(fragment),fragment);
  const original='cad6147a6cdba779661db4387c6570073aa88119';
  const sources=new Set(Array.from(html.matchAll(/https:\/\/github.com\/manfromnowhere143\/cartan\/(?:tree|blob)\/([a-f0-9]+)\/([^"#]+)/g),([,rev,file])=>{
    assert.equal(rev,original);
    return file;
  }));
  assert.equal(sources.size,8);
  for(const name of sources)execFileSync('git',['cat-file','-e',original+':'+name],{cwd:new URL('../..',import.meta.url)});
  assert.equal(html.match(/<details>/g).length,2);
  assert.match(html,/Hardware not acquired\. Study not run\./);
  assert.match(html,/not measurements from hardware or flight/);
  assert.match(html,/href="\/laboratory\/upgrade\/\?step=commission#assessment"/);
});
test('The visible time bands are proportional to the ECA-2 case, with a separate abort',()=>{
  const result=study(2);
  const {nominal:n,uncertainty_enclosure:b}=result.alternatives.find(a=>a.nominal.service_conductance_lower_W_per_K===.4);
  assert.equal(b.assessment,'unresolved');
  for(const [code,value] of Object.entries({exchange:result.nominal_inputs.exchange_seconds,nominal:n.completion_seconds,bound:b.completion_seconds,abort:b.abort_seconds_total})){
    const displayed=Number(value.toFixed(2));
    assert.ok(css.includes('.'+code+'{--length:'+displayed+'%}'));
    assert.ok(html.split('class="measure '+code+'"')[1].split('</div>')[0].includes('<strong>'+displayed+' s</strong>'));
  }
  assert.equal(n.pause_limit_seconds,80);
  assert.equal(n.abort_seconds_total,b.abort_seconds_total);
  assert.ok(html.includes('>'+n.pause_limit_seconds+' s limit<'));
});
test('The two ECA-1 offsets, dial endpoints, limit and conventional tie match the analytical model',()=>{
  const e=study(1);
  assert.equal(e.physical_data,false);
  assert.equal(e.restoration.old_epoch_evidence,'invalid');
  assert.equal(e.conventional_separating_probe.worst_case_cost,e.optimal_plan_target_6W.cost);
  assert.equal(e.optimal_plan_target_6W.cost,2);
  const limit=text('../../research/successor/eca1/model.py').match(/LIMIT_A, LIMIT_B = F\(10\), F\((\d+), (\d+)\)/);
  const kelvin=+limit[1]/+limit[2];
  assert.ok(html.includes(kelvin+' K limit'));
  assert.ok(html.includes('rotate('+(270*kelvin/8-135)+' 100 96)'));
  const offsets=['original','restored_parts_changed_contact'].map(stage=>+e.sequence_witnesses.find(s=>s.stage===stage).temperature_offsets_K[1]);
  assert.deepEqual(Array.from(html.matchAll(/class="reading" stroke-dasharray="([\d.]+) 100"/g),m=>Number(m[1])),offsets.map(t=>t*100/8));
  assert.deepEqual(Array.from(html.matchAll(/<strong>(\d+) <small>K/g),m=>Number(m[1])),offsets);
});
test('Projected land rows are bounded shoreline pairs and contain no map service',()=>{
  assert.equal(coast.length,540);
  for(const row of coast){
    assert.equal(row.length%2,0);
    assert.ok(row.every((n,i)=>Number.isInteger(n)&&Math.abs(n)<=1800&&(!i||n>=row[i-1])));
  }
  assert.doesNotMatch(text('../research-page/globe.mjs'),/fetch\(|https?:|setInterval\(/);
});
