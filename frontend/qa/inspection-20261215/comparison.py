"""Build a private, self-contained visual comparison from paired browser captures."""
from pathlib import Path
from base64 import b64encode
from html import escape
import sys
folder,output=map(Path,sys.argv[1:])
views=[
 ('assembly','Assembly','1440 × 875','Follow each leader to its component. Look between the telescope and the service bus to see the exposed seat.'),
 ('phone','Phone','390 × 844','The processor line passes below the wing. The arrows beside the part name step through the available components.'),
 ('cooling','Cooling','1440 × 875','Look along the hinges, the plate edges and the gaps between the cooling ribs.'),
 ('imager','Imager','1440 × 875','Curved optical surfaces catch the studio lights. View in assembly opens the selected imager in context.'),
]
def embed(f):return 'data:image/jpeg;base64,'+b64encode(f.read_bytes()).decode('ascii')
controls=[];figures=[]
for i,(id,title,size,description) in enumerate(views):
 controls.append(f'<button data-view="{i}" aria-pressed="{str(not i).lower()}">{title}</button>')
 imgs=''.join(f'<img alt="{title}, {phase} version" src="{embed(folder/(phase+"-"+id+".jpg"))}">' for phase in ('current','previous'))
 figures.append(f'<figure id="{id}"'+(' hidden' if i else '')+f'><div class="frame">{imgs}</div><figcaption><span>{size}</span> {escape(description)}</figcaption></figure>')
doc="""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><title>CARTAN · Inspection comparison</title>
<style>
*{box-sizing:border-box}html{color-scheme:dark;background:#07080a;color:#fff;font:14px/1.45 'Helvetica Neue',Helvetica,Arial,sans-serif}
body{margin:auto;max-width:1530px;padding:0 clamp(14px,4vw,64px) 24px}
header,nav,.switch{display:flex;align-items:center;gap:clamp(10px,2vw,28px)}
header{min-height:84px;justify-content:space-between;flex-wrap:wrap}
strong{font-size:15px;font-weight:500;letter-spacing:.28em}
button{font:inherit;white-space:nowrap;appearance:none;min-height:44px;padding:0 4px;border:none;position:relative;color:#fff;background:none;cursor:pointer}
button[aria-pressed=true]:after{content:'';position:absolute;height:1px;background:white;inset:auto 4px 4px}
button:focus-visible{outline:2px solid white;outline-offset:2px}
figure{margin:0;text-align:center}.frame{height:min(73svh,875px);position:relative}
img{width:100%;height:100%;object-fit:contain;position:absolute;inset:0;user-select:none}
body:not(.old) img+img{visibility:hidden}
figcaption{max-width:65ch;margin:20px auto 0;text-wrap:balance}
figcaption span{display:block;font:11px/2.4 ui-monospace,monospace;letter-spacing:.06em}
@media(max-width:750px){header{gap:0;padding-block:10px}nav{order:3;width:100%;justify-content:space-between}
.frame{height:auto;aspect-ratio:1440/875}#phone .frame{height:64svh;aspect-ratio:auto}button{font-size:13px}}
</style>
<header><strong>CARTAN</strong><nav aria-label="Study">CONTROLS</nav>
<div class="switch" role="group" aria-label="Release"><button aria-pressed="false" id="previous">Earlier</button><button aria-pressed="true" id="current">Current</button></div></header>
<main>FIGURES</main>
<script>
const list=[...document.querySelectorAll('[data-view]')], figures=[...document.querySelectorAll('figure')];
function select(i){figures.forEach((f,j)=>{f.hidden=i!==j;list[j].setAttribute('aria-pressed',String(i===j))})}
list.forEach((button,i)=>button.onclick=()=>select(i));
for(const b of document.querySelectorAll('.switch button'))b.onclick=()=>{
  document.body.classList.toggle('old',b.id==='previous');
  for(const other of document.querySelectorAll('.switch button'))other.setAttribute('aria-pressed',String(b===other));
};
if(innerWidth<700)select(1);
</script></html>"""
output.write_text(doc.replace('CONTROLS',''.join(controls)).replace('FIGURES',''.join(figures)))
