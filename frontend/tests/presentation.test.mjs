import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const css=read('style.css')+read('interior.css')+read('theme.css')+read('workspace.css'),app=read('app.mjs'),html=read('index.html');
// Parse nested CSS blocks so a hover rule outside a capability query fails.
function rules(text,parents=[]){
  text=text.replace(/\/\*[\s\S]*?\*\//g,'');const out=[];let start=0;
  while(start<text.length){
    const open=text.indexOf('{',start);if(open<0)break;
    const selector=text.slice(start,open).trim();let depth=1,end=open+1;
    for(;end<text.length&&depth;end++){if(text[end]==='{')depth++;else if(text[end]==='}')depth--;}
    assert.equal(depth,0,'balanced CSS blocks');const body=text.slice(open+1,end-1);
    if(selector.startsWith('@'))out.push(...rules(body,[...parents,selector]));
    else out.push({selector,body,parents});start=end;
  }return out;
}
const parsed=rules(css);
test('view adjustments stay in normal layout flow and cannot cover the schematic',()=>{
  const controls=parsed.filter(r=>/\.view-reading|\.camera-controls|\.stage-controls/.test(r.selector));
  assert.ok(controls.length);
  for(const r of controls)assert.doesNotMatch(r.body,/position\s*:\s*(fixed|absolute)|transform\s*:|backdrop-filter/);
  assert.match(html, /id="workspace-view"[^>]*aria-controls="view-reading"[^>]*aria-expanded="false"/);
  assert.doesNotMatch(html, /id="workspace-view"[^>]*aria-haspopup="dialog"/);
});
test('route and component changes cannot blank, translate or animate a surface',()=>{
  assert.doesNotMatch(app,/\.animate\s*\(|startViewTransition|currentTransition/);
  assert.doesNotMatch(css,/mix-blend-mode|data-view=laboratory/);
  for(const r of parsed.filter(r=>/backdrop-filter\s*:[^;}]*blur/.test(r.body)))assert.match(r.selector,/#workspace-inspector$/,'only the small inspector frame can filter its backdrop');
  for(const r of parsed.filter(r=>/opacity\s*:/.test(r.body))) {
    assert.doesNotMatch(r.selector,/\.surface|\.study-art|\.site-header|:focus|:hover/);
  }
});
test('keyboard focus stays visible without a white fill, shadow or geometry change',()=>{
  const focus=parsed.filter(r=>r.selector.includes('a:focus-visible'));
  assert.ok(focus.length);
  for(const r of focus){assert.match(r.body,/outline:2px solid/);assert.doesNotMatch(r.body,/background|box-shadow|transform|padding|margin|opacity/);}
  assert.doesNotMatch(app,/\.blur\s*\(/,'do not remove focus to hide the symptom');
});
test('hover is restricted to fine pointers and never moves or fills controls',()=>{
  const hover=parsed.filter(r=>r.selector.includes(':hover'));assert.ok(hover.length);
  for(const r of hover){
    assert.ok(r.parents.some(p=>p.includes('(hover:hover)')&&p.includes('(pointer:fine)')));
    assert.doesNotMatch(r.body,/background|opacity|transform|box-shadow|transition|filter|padding|margin/);
  }
});
test('public controls use bounded decorative SVGs, with no glyph pictograms',()=>{
  assert.doesNotMatch(html+app,/[↗↻▷Ⅱ×←]/);
  const icons=[...html.matchAll(/<svg\b[^>]*class="icon"[^>]*>/g)];assert.ok(icons.length>=10);
  for(const [tag] of icons){assert.match(tag,/aria-hidden="true"/);assert.match(tag,/focusable="false"/);const w=Number(tag.match(/width="(\d+)"/)[1]),h=Number(tag.match(/height="(\d+)"/)[1]);assert.ok(w>=16&&w<=24&&h===w);}
  assert.match(html, /id="motion-toggle"[^>]*aria-label="Play background motion"/);
  assert.match(app,/motionButton\.setAttribute\('aria-label',label\)/);
});
test('explorer is an explicitly explanatory schematic; concept film is not geometry',()=>{
  const explorer=html.match(/<aside class="module-scene"([\s\S]*?)<\/aside>/)[1];
  assert.match(explorer,/Explanatory spatial schematic/);assert.match(explorer,/Geometry and physical reachability unverified/);
  assert.doesNotMatch(explorer,/<img|<video|<canvas/);
  const drawings=[...html.matchAll(/<svg\b[^>]*role="img"[^>]*>/g)];assert.equal(drawings.length,2);
  for(const [tag] of drawings)assert.match(tag,/aria-labelledby=/);
  assert.match(html,/assets\/scenes\/assembly\.png/);assert.doesNotMatch(html,/assets\/vision\.jpg/);
  assert.match(html,/GENERATED ASSEMBLY CONCEPT \/ UNVALIDATED/);
});

test('only actual pointer-marked focus suppresses an outline, with forced colors preserved',()=>{
  const suppress=parsed.filter(r=>r.selector.includes('[data-pointer-focus="true"]'));
  assert.equal(suppress.length,1);assert.match(suppress[0].selector,/:focus/);
  assert.ok(suppress[0].parents.includes('@media(forced-colors:none)'));
  assert.match(read('focus-presentation.mjs'),/pointerdown/);assert.doesNotMatch(read('focus-presentation.mjs'),/\.blur\s*\(/);
  assert.match(app,/installFocusPresentation\(document\)/);
  assert.match(html,/id="spatial-viewport" data-focus-surface/,'the custom scene participates in the shared policy');
  const sceneFocus=parsed.find(r=>r.selector.includes('.scene-viewport:focus-visible'));
  assert.match(sceneFocus.selector,/:root\[data-focus-modality="keyboard"\] \.scene-viewport:focus/);
  assert.match(sceneFocus.body,/outline:2px solid var\(--focus/);
});
test('mobile cinema cannot be hidden by a width rule or crop the supplied action',()=>{
  for(const r of parsed.filter(r=>r.selector.includes('video')&&r.body.includes('display:none'))){
    assert.ok(r.parents.some(p=>p.includes('prefers-reduced-motion')));
  }
  assert.match(css,/aspect-ratio:16\/9/);assert.match(css,/object-fit:contain/);
  assert.match(html,/<video id="hero-video"[^>]* playsinline loop preload="none"/);
});
