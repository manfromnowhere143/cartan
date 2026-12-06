// Inspectable schematic renders, NOT screenshots or browser layout captures.
import {writeFile} from 'node:fs/promises';
import {sceneMesh,cameraFor,svgScene} from '../scene-geometry.mjs';
import {placeAnnotation} from '../scene-annotation.mjs';
const out=new URL('./steady-2026-11-23/',import.meta.url),mesh=sceneMesh(),camera=cameraFor();
for(const theme of ['light','dark'])for(const width of [1280,320]){
 const height=width===320?320:420,ink=theme==='dark'?'#fff':'#101419',bg=theme==='dark'?'#07090b':'#fff';
 const before=`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height+100}" viewBox="0 0 ${width} ${height+100}"><rect width="100%" height="100%" fill="${bg}"/>${svgScene(mesh,camera,width,height,'retention',theme)}`;
 const p=placeAnnotation(mesh,camera,width,height,'retention');
 const x=p.kind==='leader'?p.label.x:16,y=p.kind==='leader'?p.label.y:height+8;
 const leader=p.kind==='leader'?`<path d="M${p.point.x} ${p.point.y} L${p.bend.x} ${p.bend.y} L${p.end.x} ${p.end.y}" fill="none" stroke="${ink}" stroke-width="1"/><circle cx="${p.point.x}" cy="${p.point.y}" r="2" fill="${ink}"/>`:'';
 const label=`<g fill="${ink}" font-family="Arial,sans-serif"><text x="${x}" y="${y+16}" font-size="15">Host retention</text><text x="${x}" y="${y+37}" font-size="12">Attachment to the host;</text><text x="${x}" y="${y+54}" font-size="12">no latch design is established.</text><text x="${x}" y="${y+76}" font-size="10" text-decoration="underline">Inspect this part</text></g>`;
 await writeFile(new URL(`drawing-${width}-${theme}-before.svg`,out),before+'</svg>');
 await writeFile(new URL(`drawing-${width}-${theme}-after.svg`,out),before+leader+label+'</svg>');
}
