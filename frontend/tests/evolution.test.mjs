import { test } from 'node:test';
import { compactView } from '../evolution/framing.mjs';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { decode, encode, compareMass, timeCase, separation, parts } from '../evolution/state.mjs';

const read = rel => JSON.parse(readFileSync(new URL('../../research/'+rel,import.meta.url)));
const published = read('successor/eca2/results.json');
const physical = read('foundations/physical-support/results.json');
const pose = read('foundations/minimum-support/verification.json');

test('URL states preserve each meaningful study choice and zero angle',()=>{
  for(const query of ['', '?step=3&reveal=0','?step=2&reveal=100','?view=research',
    '?view=laboratory&branch=abort&mode=nominal','?view=laboratory&study=heat&material=2',
    '?view=laboratory&study=alignment&angle=0&layout=triangle',
    ...Object.keys(parts).map(part=>'?step=3&view=assembly&split=0&part='+part)]){
    const state=decode(query);
    assert.deepEqual(decode(encode(state)),state);
  }
});
test('unsupported views, impossible parts and unbounded inputs stay out of the scene',()=>{
  assert.equal(encode(decode('?view=untrusted&step=Infinity&reveal=x')),'/');
  assert.equal(decode('?view=assembly&step=2&part=sensor').selected,'');
  assert.equal(decode('?view=assembly&part=constructor').selected,'');
  assert.equal(decode('?view=assembly&split=300').split,100);
  assert.equal(decode('?step=-1&reveal=50').compare,null);
  assert.equal(decode('?view=laboratory&angle=NaN').angle,55);
  assert.equal(decode('?view=laboratory&angle=90.78').angle,90);
});
test('time readings distinguish nominal completion, bound, and independent abort',()=>{
  const row=published.alternatives.find(r=>r.nominal.service_conductance_lower_W_per_K===.4);
  const n=row.nominal,u=row.uncertainty_enclosure;
  const readings={nominal:n.completion_seconds,bounded:u.completion_seconds,
    limit:n.pause_limit_seconds,abort:n.abort_seconds_total};
  assert.equal(published.nominal_inputs.exchange_seconds,60);
  for (const [mode,record] of [['nominal',n],['bounded',u]]) {
    const result=timeCase(readings,mode,'complete');
    assert.equal(result.worst,record.worst_paused_seconds);
    assert.equal(result.active.toFixed(2),mode==='nominal'?'68.62':'89.04');
    assert.equal(result.controlling,mode==='nominal'?'abort':'complete');
    assert.equal(timeCase(readings,mode,'abort').margin,0);
    assert.equal(timeCase(readings,mode,'abort').active,record.abort_seconds_total);
  }
  assert.equal(u.assessment,'unresolved');
});
test('stronger compact graphite comparisons reverse the sign at the same contact budget',()=>{
  const rows=physical.comparisons.filter(r=>r.contact_budget_K_W===.02);
  assert.deepEqual(rows.map(r=>r.material),['6061-T6','PGS-25um','PGS-10um']);
  assert.deepEqual(rows.map(r=>compareMass(r).word),['lighter','heavier','heavier']);
  assert.deepEqual(rows.map(r=>compareMass(r).grams.toFixed(1)),['-6107.6','25.6','61.3']);
  for(const r of rows)assert.ok(Math.abs(compareMass(r).grams/1000+r.maximum_extra_shared_overhead_kg)<1e-10);
  assert.equal(compareMass({fixed_bulk_kg:0,shared_short_bulk_kg:0}).word,'equal');
});
test('normalized displacement agrees with a direct 3D rotation over the full slider',()=>{
  assert.equal(pose.ranks.two_points,5);
  assert.equal(pose.ranks.five_collinear,5);
  assert.equal(pose.ranks.planar_triangle,6);
  for(let angle=0;angle<=90;angle++){
    const theta=angle*Math.PI/180;
    for(const radius of [0,1,1.7,2.85]){
      const delta=Math.hypot(radius*Math.cos(theta)-radius,radius*Math.sin(theta));
      assert.ok(Math.abs(separation(angle,radius)-delta)<1e-12);
    }
  }
  assert.equal(separation(90).toFixed(2),'1.41');
});

test('entry and live camera select by the stage, including both exact boundaries',()=>{
  assert.equal(compactView(453,360),true);
  assert.equal(compactView(649,460),true);
  assert.equal(compactView(650,460),false);
  assert.equal(compactView(639,400),true);
  assert.equal(compactView(640,400),false);
  assert.equal(compactView(540,246),false);
});
