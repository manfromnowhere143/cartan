// A proposed imaging observatory in arbitrary drawing units. No measured geometry.
// Local +Z follows the aperture, +X the array boom. Moving assemblies are independent
// of the analytical cases. Highlighting a part never assigns it a test result.
import * as T from 'three';
import { RoundedBoxGeometry } from './RoundedBoxGeometry.js';
import { mergeGeometries } from './BufferGeometryUtils.js';

const PI = Math.PI, TAU = PI * 2;
const vec = (x, y, z) => new T.Vector3(x, y, z);
function surface(color, metalness, roughness, extra = {}) {
  return new T.MeshStandardMaterial({ color, metalness, roughness, ...extra });
}

function cells() {
  const map = document.createElement('canvas');
  map.width = 1024;
  map.height = 768;
  const c = map.getContext('2d');
  c.fillStyle = '#aeb0b2';
  c.fillRect(0, 0, 1024, 768);
  for (let i = 0; i < 12; i++) for (let j = 0; j < 8; j++) {
    const x = i * 1024 / 12, y = j * 96, size = 1024 / 12;
    const v = 29 + (i * 17 + j * 41) % 11;
    c.fillStyle = 'rgb(' + v + ',' + (v + 2) + ',' + (v + 5) + ')';
    c.beginPath();
    c.roundRect(x + 1, y + 1, size - 2, 94, 6);
    c.fill();
    c.fillStyle = '#70737b';
    for (let k = 1; k < 19; k++) c.fillRect(x + 3, y + k * 5, size - 6, .68);
    c.fillStyle = '#bdbfc4';
    c.fillRect(x + 21, y + 1, 1.2, 94);
    c.fillRect(x + 63, y + 1, 1.2, 94);
  }
  const t = new T.CanvasTexture(map);
  t.colorSpace = T.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function plate() {
  const canvas = document.createElement('canvas');
  canvas.width = 768; canvas.height = 144;
  const c = canvas.getContext('2d');
  c.fillStyle = '#0c1014'; c.font = '600 88px Helvetica, Arial';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.letterSpacing = '17px';
  c.fillText('CARTAN', 390, 77);
  const map = new T.CanvasTexture(canvas);
  map.colorSpace = T.SRGBColorSpace;
  return new T.MeshBasicMaterial({map, transparent:true, depthWrite:false});
}

// RoundedBoxGeometry emits triangle corners in BoxGeometry face order.
// Reuse the original face grid, leaving hard normals at separate vertices.
// All other primitives already arrive indexed. Never weld across a UV seam.
const bevelSegments=2, divisions=2*bevelSegments+1;
const grid=new T.BoxGeometry(1,1,1,divisions,divisions,divisions);
function indexedBevel(size,radius) {
  const shape=new RoundedBoxGeometry(...size,bevelSegments,radius);
  const index=grid.index;
  const count=grid.attributes.position.count;
  for(const name of ['position','normal']){
    const src=shape.attributes[name].array, dst=new Float32Array(count*3);
    for(let i=0;i<index.count;i++){
      const at=index.array[i]*3;
      dst[at]=src[3*i];dst[at+1]=src[3*i+1];dst[at+2]=src[3*i+2];
    }
    shape.setAttribute(name,new T.BufferAttribute(dst,3));
  }
  shape.deleteAttribute('uv');
  return shape.setIndex(index);
}

// Bake repeated trim, struts, cells and fasteners into batches per moving assembly.
// This keeps the pick target at component level instead of one draw per screw.
function assembly(parent, id, anchor, offset, build) {
  const g = new T.Group();
  g.name = id;
  g.userData.anchor = vec(...anchor);
  g.userData.offset = vec(...offset);
  const batches = new Map();
  function add(mat, geom, pos = [0, 0, 0], rotation = [0, 0, 0]) {
    if (!mat.map) geom.deleteAttribute('uv');
    geom.clearGroups();
    if (rotation.isQuaternion) geom.applyQuaternion(rotation);
    else geom.applyMatrix4(new T.Matrix4().makeRotationFromEuler(new T.Euler(...rotation)));
    geom.translate(...pos);
    if (!batches.has(mat)) batches.set(mat, []);
    batches.get(mat).push(geom);
  }
  function box(mat, size, pos, r = 0, rot) {
    add(mat, r ? indexedBevel(size,r) : new T.BoxGeometry(...size), pos, rot);
  }
  function rod(mat, start, end, radius, sides = 10) {
    const a = vec(...start), b = vec(...end), d = b.clone().sub(a);
    add(mat, new T.CylinderGeometry(radius, radius, d.length(), sides),
      a.lerp(b, .5).toArray(), new T.Quaternion().setFromUnitVectors(vec(0, 1, 0), d.normalize()));
  }
  function disk(mat, z, radius, depth, sides = 80, aft = radius, x = 0, y = 0) {
    add(mat, new T.CylinderGeometry(radius, aft, depth, sides), [x, y, z], [PI/2, 0, 0]);
  }
  function ring(mat, z, outer, inner, depth, segments = 96) {
    const d = depth / 2, b = Math.min(.012, depth * .2, (outer - inner) * .35);
    const loop = [[inner, -d+b],[inner+b, -d],[outer-b, -d],[outer, -d+b],[outer, d-b],
      [outer-b, d],[inner+b, d],[inner, d-b],[inner, -d+b]].map(p => new T.Vector2(...p));
    add(mat, new T.LatheGeometry(loop, segments), [0, 0, z], [PI/2, 0, 0]);
  }
  function arc(mat, r, z, length, start, span, n = 18) {
    add(mat, new T.CylinderGeometry(r, r, length, n, 1, true, start, span), [0,0,z], [PI/2,0,0]);
  }
  function cable(mat, points, r = .012) {
    add(mat, new T.TubeGeometry(new T.CatmullRomCurve3(points.map(p => vec(...p))), 26, r, 8));
  }
  build({add, box, rod, disk, ring, arc, cable});
  for (const [mat, geometries] of batches) {
    const mesh = new T.Mesh(mergeGeometries(geometries), mat);
    mesh.castShadow = !mat.transparent;
    mesh.receiveShadow = true;
    g.add(mesh);
    for (const geo of geometries) geo.dispose();
  }
  parent.add(g);
  return g;
}

export function createObservatory() {
  const root = new T.Group();
  const silver = surface(0xe3e4e5, .83, .27);
  const satin = surface(0xd7d7d5, .74, .36);
  const bright = surface(0xf6f6f5, .94, .17);
  const dark = surface(0x222427, .74, .31);
  const graphite = surface(0x38393a, .68, .34);
  const black = surface(0x0c0e10, .35, .48);
  const mirror = surface(0x525b64, .96, .105);
  const glass = surface(0x121518, .63, .16, {map:cells()});
  glass.color.setHex(0xd9dce2);
  const mark = plate();
  const parts = [];
  const make = (...args) => {
    const g = assembly(root, ...args);
    parts.push(g);
    return g;
  };
  const point = (r, a, z) => [r * Math.cos(a), r * Math.sin(a), z];
  const around = (count, fn, shift = 0) => {
    for (let i = 0; i < count; i++) fn(i, TAU * i / count + shift);
  };

  // A dark optical well, secondary mirror and spider supported from the lip.
  const optics = make('optics', [.63, -.63, 2.35], [0, 0, 1.52],
    ({disk, rod, ring, arc, add}) => {
      ring(dark, 1.52, .935, .885, 1.49);
      ring(silver, .88, .976, .903, .14);
      ring(black, 1.59, .89, .855, 1.35);
      disk(mirror, 1.66, .854, .05);
      // Concentric knife-edge baffles give the telescope real depth at grazing views.
      for (let i = 0; i < 8; i++) ring(i % 3 ? graphite : dark, 1.71 + i*.075, .87, .808+i*.004, .019);
      ring(bright, 2.299, .974, .846, .066);
      ring(dark, 2.346, .948, .839, .034);
      ring(satin, 2.365, .949, .929, .019);
      ring(bright, 2.374, .853, .841, .012);
      around(3, (i, a) => {
        rod(graphite, point(.15,a,2.18), point(.863,a,2.27), .022, 6);
        rod(silver, point(.153,a,2.2), point(.863,a,2.292), .009, 6);
        disk(bright, 2.352, .028, .031, 12, .028, ...point(.902,a,0).slice(0,2));
      }, PI/2);
      disk(dark, 2.16, .18, .22, 48, .135);
      disk(bright, 2.28, .166, .026);
      disk(black, 2.31, .141, .036);
      disk(graphite, 2.337, .099, .02);
      around(12, (i, a) => {
        arc(i % 4 === 0 ? silver : satin, .952, 1.584, 1.26, a + .006, TAU / 12 - .012);
        for (const z of [1.046,2.125]) {
          rod(dark, point(.947,a,z), point(.963,a,z), .022);
          rod(bright, point(.963,a,z), point(.968,a,z), .012);
        }
      });
      for (const z of [.994, 2.173, 2.228]) ring(silver, z, .976, .936, .032);
      ring(graphite, 2.205, .967, .912, .016);
      // A printed identifier on the sunshade, facing the visible side.
      add(mark, new T.PlaneGeometry(.74,.138), [.944,.216,1.63],[0,PI/2,.0]);
    });

  // An open truss separates the optical bench from the service bus.
  make('frame', [0,.91,.75], [0,0,0], ({disk,ring,rod,box,cable}) => {
    disk(black,.244,.59,1.12,48);
    // The annular seat is visible down the detached optical axis. Keep its
    // mating face below the assembled tube, with a recessed central well.
    ring(graphite,.807,.548,.243,.045,48);
    ring(silver,.834,.533,.497,.013,48);
    ring(silver,.834,.329,.313,.016,48);
    ring(black,.826,.296,.228,.04,48);
    ring(graphite,.812,.196,.146,.013,36);
    around(6,(i,a)=>{
      const [x,y]=point(.416,a,0);
      disk(black,.83,.057,.009,12,.057,x,y);
      disk(silver,.839,.037,.011,8,.037,x,y);
      disk(graphite,.845,.017,.003,6,.017,x,y);
    },PI/6);
    for (let i=0; i<14; i++) ring(i%4 ? graphite : silver, -.23+i*.069, .626,.545,.021,40);
    for (const z of [-.265,.747]) {
      ring(silver,z,.945,.554,.09,24);
      ring(graphite,z+.06,.917,.55,.04,24);
    }
    around(12, (i,a) => {
      const b = a+PI/6;
      rod(silver, point(.871,a,-.235),point(.871,b,.75),.037);
      rod(bright, point(.903,b,-.235),point(.903,a,.75),.022);
      for (const z of [-.16,.673]) rod(dark,point(.877,a,z-.057),point(.877,a,z+.057),.059);
      box(satin,[.13,.107,.12],point(.941,a,.751),.014,[0,0,a]);
    });
    for(let j=0;j<3;j++) cable(j===1?silver:dark,[[.43,.66,-.65],[.52,.758,-.24],
      [.42+j*.05,.798,.22],[.43+j*.05,.821,.52],[.434,.752,.84]],.018);
  });

  make('bus',[.749,.749,-1.16],[0,0,-.79],({box,disk,ring,rod,cable}) => {
    disk(graphite,-.948,1.015,1.28,12);
    for (const z of [-1.57,-1.43,-.49,-.335]) ring(bright,z,1.044,.907,.056,12);
    around(12,(i,a) => {
      const p = (r,z) => point(r,a,z);
      box(i%3===0?dark:silver,[.077,.494,.911],p(1.005,-.963),.022,[0,0,a]);
      box(i%3===0?graphite:satin,[.038,.447,.813],p(1.053,-.968),.017,[0,0,a]);
      if (i%3===1) {
        for(let k=0;k<6;k++) box(dark,[.016,.35,.022],p(1.076,-1.25+k*.063),0,[0,0,a]);
      }
      for(const z of [-1.32,-.596]) for(const sign of [-1,1]) {
        const angle = a+sign*.167;
        rod(dark, point(1.077,angle,z), point(1.105,angle,z), .019);
      }
      rod(silver,point(.96,a,-1.57),point(.675,a+PI/6,-1.945),.031);
    },PI/12);
    disk(dark,-1.764,.755,.33,36,.627);
    ring(bright,-1.945,.702,.534,.097,48);
    disk(graphite,-2.013,.565,.124,48,.457);
    around(6,(i,a)=> {
      disk(silver,-2.058,.103,.171,20,.077,...point(.42,a,0).slice(0,2));
      disk(black,-2.15,.069,.012,20,.065,...point(.42,a,0).slice(0,2));
    });
    cable(black,[[.65,.7,-1.43],[.683,.855,-1.61],[.542,.68,-1.84],[.39,.466,-1.96]],.034);
  });

  const processor = make('compute',[.99,.51,.155],[1.44,.42,1.1],({box,rod})=>{
    box(black,[.29,.72,.868],[.917,.246,.209],.04,[0,0,.267]);
    box(satin,[.275,.642,.774],[.989,.267,.209],.037,[0,0,.267]);
    box(graphite,[.071,.54,.665],[1.136,.306,.21],.024,[0,0,.267]);
    for(let i=0;i<10;i++)box(silver,[.06,.487,.019],[1.178,.319,-.059+i*.06],.006,[0,0,.267]);
    for(const z of [-.153,.569])rod(silver,[1.126,.086,z],[.996,.58,z],.031);
  });
  const processor2 = make('compute',[1.25,.48,.225],[1.44,.42,1.1],({box,rod})=>{
    box(black,[.32,.8,.88],[.99,.26,.175],.066,[0,0,.267]);
    for(const z of [-.036,.382]) {
      box(satin,[.292,.764,.384],[1.125,.313,z],.04,[0,0,.267]);
      box(dark,[.04,.556,.265],[1.27,.348,z],.022,[0,0,.267]);
      for(let i=0;i<5;i++)box(bright,[.068,.024,.27],[1.348-i*.027,.165+i*.099,z],.006,[0,0,.267]);
      for(const y of [.02,.62]){
        const x=1.358-y*.274;
        rod(dark,[x-.021,y,z],[x+.022,y,z],.027,12);
        rod(bright,[x+.022,y,z],[x+.026,y,z],.014,6);
      }
      rod(silver,[1.282,.094,z],[1.288,.096,z+.089],.018);
    }
  });

  // Two wings, with independent joints, yokes and a grid of photovoltaic cells.
  for (const side of [-1,1]) {
    make('array',[side*3.71,0,-.73],[side*1.27,.49,-.21],({box,rod,add,cable})=>{
      const x = n=>side*n;
      for(const [a,b,r,mat] of [[.86,1.403,.191,graphite],[1.064,1.222,.239,silver],
        [1.254,1.332,.216,bright],[1.43,1.6,.137,silver],[1.55,1.75,.093,dark]]) {
        rod(mat,[x(a),0,-.898],[x(b),0,-.898],r,40);
      }
      for(const dir of [-1,1]) {
        rod(silver,[x(1.36),0,-.9],[x(1.96),0,-.9+dir*.642],.035);
        rod(graphite,[x(1.42),-.064,-.9],[x(1.945),-.064,-.9+dir*.647],.017);
      }
      cable(dark,[[x(1.07),.1,-.76],[x(1.33),.217,-.637],[x(1.64),.067,-.672],[x(1.91),.02,-.508]],.019);
      for(let i=0;i<3;i++) {
        const cx=x(2.422+i*1.06);
        box(silver,[1.041,.058,1.556],[cx,0,-.9],.014);
        box(black,[1.014,.066,1.513],[cx,0,-.9]);
        for(let k=0;k<2;k++) {
          add(glass,new T.PlaneGeometry(.984,.719),[cx,.035,-1.273+k*.747],[-PI/2,0,0]);
          for(const sign of [-1,1]) box(bright,[.039,.041,.128],[cx+sign*.505,.042,-1.273+k*.747]);
        }
        for(const sign of [-1,1]){
          box(graphite,[1.002,.013,.047],[cx,-.037,-.9+sign*.54]);
          rod(dark,[cx-.453,-.05,-.9+sign*.63],[cx+.45,-.05,-.9-sign*.63],.012);
        }
      }
    });
  }
  const radiator = make('cooling',[0,1.238,-1.03],[0,1.48,-.35],({box,rod})=>{
    box(graphite,[.896,.18,1.173],[0,1.027,-.951],.039);
    box(silver,[.942,.101,1.252],[0,1.142,-.951],.03);
    // A dark reveal between the conducting plate and the satin ribs.
    box(graphite,[.884,.023,1.109],[0,1.197,-.951],.008);
    for(let i=0;i<11;i++) box(satin,[.067,.035,1.064],[-.396+.079*i,1.222,-.951],.008);
    for(const side of [-1,1]){
      for(const z of [-1.402,-.951,-.5]){
        const x=side*.462;
        rod(graphite,[x,1.205,z-.084],[x,1.205,z+.084],.043,16);
        rod(silver,[x,1.205,z-.047],[x,1.205,z+.047],.044,16);
      }
      for(const z of [-1.53,-.372]) {
        const x=side*.373;
        rod(graphite,[x,1.191,z],[x,1.204,z],.027,12);
        rod(silver,[x,1.204,z],[x,1.208,z],.014,6);
      }
    }
    for(const side of [-1,1]) rod(bright,[.47*side,1.175,-1.521],[.47*side,1.175,-.356],.033);
  });
  const fins = [];
  for(const side of [-1,1]) {
    const fin=make('cooling',[0,1.34,-1.525],[0,1.48,-.35],({box,rod})=>{
      box(graphite,[.819,.052,1.214],[side*.421,0,0],.014);
      box(satin,[.791,.065,1.161],[side*.421,0,0],.011);
      for(let i=0;i<13;i++)box(silver,[.026,.016,1.102],[side*(.058+i*.06),.04,0]);
      for(const z of [-.24,.24]) {
        rod(graphite,[0,0,z-.126],[0,0,z+.126],.041,12);
        for(const end of [-1,1]){
          const at=z+end*.106;
          rod(bright,[0,0,at-.012],[0,0,at+.012],.043,12);
        }
      }
      for(const sign of [-1,1])rod(bright,[0,0,sign*.57],[side*.825,0,sign*.57],.015);
    });
    fin.userData.side=side;
    fins.push(fin);
  }

  const imager = make('sensor',[-.245,1.253,1.45],[-.15,1.11,1.46],({box,disk,rod,add})=>{
    box(graphite,[.765,.332,1.215],[-.245,1.016,1.3],.056);
    box(silver,[.702,.28,1.07],[-.245,1.116,1.285],.061);
    box(graphite,[.425,.018,.69],[-.245,1.256,1.235],.009);
    box(silver,[.404,.017,.671],[-.245,1.265,1.235],.008);
    for(const x of [-.4,-.09])for(const z of [.964,1.508]){
      rod(dark,[x,1.27,z],[x,1.278,z],.015,10);
    }
    for (const x of [-.409,-.081]) {
      disk(dark,1.883,.15,.31,32,.135,x,1.149);
      disk(bright,2.027,.159,.04,32,.162,x,1.149);
      disk(dark,2.054,.139,.026,40,.136,x,1.149);
      // A spherical front element gives the small imager two moving
      // specular reflections instead of a pair of flat black circles.
      disk(graphite,2.069,.108,.011,40,.106,x,1.149);
      add(mirror,new T.SphereGeometry(.226,40,8,0,TAU,0,.454),
        [x,1.149,1.872],[PI/2,0,0]);
      // An unbroken bevel catches the rim light as the imager turns.
      add(silver,new T.TorusGeometry(.117,.004,6,40),[x,1.149,2.069]);
      around(6,(_,a)=>{
        const u=x+Math.cos(a)*.147, v=1.149+Math.sin(a)*.147;
        disk(dark,2.048,.008,.005,6,.008,u,v);
      });
      rod(satin,[x,1.24,.89],[x,1.24,1.68],.038);
    }
  });
  const clamp = t => Math.min(1,Math.max(0,t));
  function update(t, split, selected, isolation) {
    // Discrete identities exchange outside the bay. Never tween analytical values.
    for(const g of parts) {
      g.position.copy(g.userData.offset).multiplyScalar(split);
      g.visible = !isolation || g.name === selected;
      if (g === processor || g === processor2) {
        const replacement = g === processor2;
        g.visible &&= replacement ? t >= .5 : t < .5;
        const travel = Math.sin(PI*clamp(t));
        g.position.addScaledVector(g.userData.offset, travel);
      }
      if (g === imager) {
        g.visible &&= t>2 || (selected==='sensor' && isolation);
        if (!isolation) g.position.addScaledVector(g.userData.offset, (1-clamp(t-2))*1.38);
      }
      if (fins.includes(g)) {
        const s = g.userData.side;
        g.visible &&= t>1;
        g.position.add(vec(s*.462,1.205,-.951));
        g.rotation.z=s*(1.6-1.29*clamp(t-1));
      }
    }
  }
  return { root, parts, update };
}
