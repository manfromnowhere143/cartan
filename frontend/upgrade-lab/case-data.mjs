/** Display-only projection of the published ECA-2 analytical case.
 * Not a trajectory, sensor feed, operative instruction, or physical evidence.
 */
export const REVISION = 'cad6147a6cdba779661db4387c6570073aa88119';
export const SOURCE = 'https://github.com/manfromnowhere143/cartan/tree/' + REVISION + '/research/successor/eca2';
export const RESULTS = 'https://github.com/manfromnowhere143/cartan/blob/' + REVISION + '/research/successor/eca2/results.json';
export const BUDGET = 80;
export const MARKS = Object.freeze({ exchange: 60, completion: 68.62, nominal: 80, bounded: 89.04, abort: 80 });
export const STEPS = Object.freeze([
  {id:'prepare', number:'01', label:'Prepare', cue:'Set the limit', title:'Define what has to keep running.',
   body:'The model keeps an essential heat load active while payload processing pauses. The illustrative buffer gives the operation 80 seconds.',
   reading:'80.00', unit:'s', metric:'Allowed interruption', conclusion:'A budget is an assumption, not a measurement.', flag:'Model assumption',
   scene:'Host and replacement module', sceneNote:'The module changes. The host’s modeled essential heat load stays active.'},
  {id:'exchange', number:'02', label:'Exchange', cue:'Replace the module', title:'The exchange fits.',
   body:'The example assigns 60 seconds to the exchange. That leaves 20 seconds in the pause budget, but the replacement is not yet commissioned.',
   reading:'60.00', unit:'s', metric:'Stipulated exchange', conclusion:'Finishing the swap does not establish readiness.', flag:'Stipulated time',
   scene:'Module separated from the host', sceneNote:'Illustrative relationship. The scene is not a physical motion trace.'},
  {id:'commission', number:'03', label:'Commission', cue:'Check the whole operation', title:'The upgrade might not.',
   body:'Check the full interruption, not only the exchange. Compare the modeled cooldown with the alternative abort path.',
   reading:'89.04', unit:'s', metric:'Bounded worst branch', conclusion:'Within budget is not established.', flag:'Unresolved',
   scene:'Replacement module and shared utility', sceneNote:'The calculation includes cooldown. No activation or useful-output result was measured.'},
  {id:'abort', number:'04', label:'Abort branch', cue:'Inspect recovery', title:'Recovery has no margin.',
   body:'The model assumes a 20-second abort allowance. After the 60-second exchange, that uses the entire illustrative buffer. Recovery feasibility was not demonstrated.',
   reading:'0.00', unit:'s', metric:'Modeled buffer margin', conclusion:'A branch in the model is not a proven recovery path.', flag:'No proven recovery',
   scene:'Host with the alternative path highlighted', sceneNote:'This is the alternative branch, not a fourth step in the normal procedure.'}
]);
export function readState(input) {
  const params = new URLSearchParams(input);
  const step = params.get('step');
  return { step: STEPS.some(s=>s.id===step) ? step : 'prepare', mode: params.get('mode')==='nominal' ? 'nominal' : 'bounded',
    evidence:params.get('evidence')==='1' };
}
export function stateURL(state, url) {
  const next=new URL(url);
  for(const key of ['step','mode','evidence']) next.searchParams.delete(key);
  if(state.step!=='prepare') next.searchParams.set('step',state.step);
  if(state.mode==='nominal') next.searchParams.set('mode','nominal');
  if(state.evidence) next.searchParams.set('evidence','1');
  return next;
}
