export const chapters = [
  {name:'Initial orbit', title:'Spacecraft|that evolve.', description:'An observatory designed to gain new capabilities after launch, one physical change at a time.', part:'optics'},
  {name:'Processing', title:'Change the|processor.', description:'A second processing channel could turn more images into usable observations. It also puts more heat into the spacecraft.', part:'compute'},
  {name:'Cooling', title:'Renew the|heat path.', description:'Replace the cooling hardware that the next instrument will need. Where does the heat go during the handover?', part:'cooling'},
  {name:'New instrument', title:'See another|wavelength.', description:'A proposed second imager shares the observatory. Before its data are useful, both instruments must agree on where they point.', part:'sensor'}
];
export const parts = {
  optics: ['Telescope','The optical assembly collects light. Its alignment must survive work on the service frame.'],
  sensor: ['Second imager','A proposed companion channel could observe a different spectral band. Its registration to the first image needs independent verification.'],
  frame: ['Reference frame','The truss connects the telescope to the bus. Motion at a joint can shift the image even when power and data remain available.'],
  compute: ['Processor','A replaceable cassette processes the images. Its thermal contact can change after removal, even if the same part goes back.'],
  cooling: ['Heat rejection','A radiator must receive heat and radiate it away. A larger panel does little if the conducting path cannot reach it.'],
  bus: ['Service bus','Power, timing and communications support the instrument. A shared connection can disable two otherwise independent sources.'],
  array: ['Solar wings','The arrays supply electrical power. Storage and alternative supply paths determine what could continue during a change.']
};
export const views = ['evolution','assembly','laboratory','research'];
const oneOf = (value,list) => list.includes(value) ? value : list[0];
const number = (v,max,fallback) => v!==null && v.trim()!=='' && Number.isFinite(+v)
  ? Math.round(Math.min(max,Math.max(0,+v))) : fallback;
export function decode(search) {
  const p=new URLSearchParams(search);
  const view=oneOf(p.get('view'),views);
  const step=number(p.get('step'),3,0);
  const selected=oneOf(p.get('part'),['',...Object.keys(parts)]);
  return {view,step,compare:view==='evolution'&&step>0&&p.has('reveal')?number(p.get('reveal'),100,50):null,
    angle:number(p.get('angle'),90,55), triangle:p.get('layout')==='triangle',
    selected:view==='assembly' && (step===3||selected!=='sensor') ? selected : '',
    split:number(p.get('split'),100,100), study:oneOf(p.get('study'),['time','heat','alignment']),
    mode:oneOf(p.get('mode'),['bounded','nominal']),
    material:number(p.get('material'),2,0), branch:oneOf(p.get('branch'),['complete','abort'])};
}
export function encode(s) {
  const p = new URLSearchParams();
  if(s.view!=='evolution')p.set('view',s.view);
  if(s.step)p.set('step',s.step);
  if(s.view==='evolution'&&s.compare!=null&&s.step>0)p.set('reveal',s.compare);
  if(s.view==='assembly'){
    if(s.selected)p.set('part',s.selected);
    if(s.split!==100)p.set('split',s.split);
  }
  if(s.view==='laboratory'){
    if(s.study==='alignment'){
      p.set('study','alignment');
      if(s.triangle)p.set('layout','triangle');
      if(s.angle!==55)p.set('angle',s.angle);
    } else if(s.study==='heat'){
      p.set('study','heat');
      if(s.material)p.set('material',s.material);
    } else {
      if(s.mode==='nominal')p.set('mode','nominal');
      if(s.branch==='abort')p.set('branch','abort');
    }
  }
  return p.size ? '?'+p : '/';
}
export function compareMass(row) {
  const grams=1000*(row.shared_short_bulk_kg-row.fixed_bulk_kg);
  return {grams, word:grams>0?'heavier':grams<0?'lighter':'equal'};
}
export function timeCase(data,mode,branch) {
  const complete=data[mode];
  const active=branch==='abort'?data.abort:complete;
  return {complete, active, margin:data.limit-active,
    worst:Math.max(data.abort,complete), controlling:complete>data.abort?'complete':'abort'};
}

// Section 4 of the overlap study. Proper rotation about the x axis preserves
// all collinear landmarks. Distances are normalized to the unit offset.
export function separation(degrees, radius=1) {
  return 2*radius*Math.abs(Math.sin(degrees*Math.PI/360));
}
