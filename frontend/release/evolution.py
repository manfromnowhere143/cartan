"""Prepare the public observatory within CARTAN’s source-bound release."""
import base64
import html
import re
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess


HERE = Path(__file__).resolve().parents[1] / "evolution"
ROOT = HERE.parents[1]
THREE = HERE / "node_modules/three"
REVISION = "4fc3d1724b698cc6f529bf50982c89def6ead1ae"


def hash_file(path):
    return sha256(path.read_bytes()).hexdigest()


def studies():
    """Project exact published results. The concept mesh never enters this step."""
    records = {}
    def read(rel):
        data = (ROOT / rel).read_bytes()
        original = subprocess.check_output(["git", "show", REVISION + ":" + rel], cwd=ROOT)
        if data != original:
            raise ValueError("Review the study revision before changing " + rel)
        records[rel] = sha256(data).hexdigest()
        return json.loads(data)

    physical = read("research/foundations/physical-support/results.json")
    eca = read("research/successor/eca2/results.json")
    frame = read("research/foundations/minimum-support/verification.json")
    row, = [r for r in eca["alternatives"] if r["nominal"]["service_conductance_lower_W_per_K"] == .4]
    n, u = row["nominal"], row["uncertainty_enclosure"]
    if n["abort_seconds_total"] != u["abort_seconds_total"] or u["assessment"] != "unresolved":
        raise ValueError("ECA-2 branch interpretation changed")
    return {
        "revision": REVISION, "sources": records,
        "time": {"limit": n["pause_limit_seconds"], "exchange": eca["nominal_inputs"]["exchange_seconds"],
                 "nominal": n["completion_seconds"], "bounded": u["completion_seconds"],
                 "abort": n["abort_seconds_total"]},
        "ranks": frame["ranks"], "tube": physical["co_routed_tube_ideal_heat_W"],
        "heat": [r for r in physical["comparisons"] if r["contact_budget_K_W"] == .02],
    }


def entrance(source):
    start = source.index('<nav class="home-nav"')
    end = source.index("</nav>", start)
    links = source[start:end]
    old = 'href="/laboratory/"'
    if links.count(old) != 1:
        raise ValueError("Review the original entrance before binding the study")
    return source[:start] + links.replace(old, 'href="/evolution/"') + source[end:]


def observatory(site):
    if not (THREE / "package.json").exists():
        raise SystemExit("Run npm ci --ignore-scripts in frontend/evolution first")
    if json.loads((THREE / "package.json").read_text())["version"] != "0.186.0":
        raise ValueError("Unreviewed Three.js release")
    assets = site / "evolution"
    assets.mkdir()
    shutil.copyfile(HERE / "index.html", assets / "index.html")
    for name in ["study.css", "study.mjs", "state.mjs", "framing.mjs", "scene.mjs", "observatory.mjs",
                 "three.module.js", "three.core.js", "RoundedBoxGeometry.js", "BufferGeometryUtils.js"]:
        src = HERE / name
        if name.startswith("three."):
            src = THREE / "build" / name
        if name in ["RoundedBoxGeometry.js", "BufferGeometryUtils.js"]:
            src = THREE / "examples/jsm" / ("utils" if name.startswith("Buffer") else "geometries") / name
        (assets / name).write_text(src.read_text().replace("from 'three';", "from './three.module.js';"))
    shutil.copyfile(THREE / "LICENSE", assets / "THREE-LICENSE.txt")
    for name in ("entry-compact.webp", "entry-wide.webp", "limb.webp", "orbit-sky.webp", "orbit.webp", "orbit-1.webp", "orbit-2.webp",
                 "orbit-3.webp", "static.css", "pwa.mjs", "observatory.jpg"):
        shutil.copyfile(HERE / name, assets / name)
    (assets / "results.mjs").write_text("export default " + json.dumps(studies(), indent=2) + ";\n")


# Each image is captured directly from the illustration on the corresponding page.
PREVIEWS = {
    "/evolution/": ("/evolution/observatory.jpg",
        "Illustrated orbital observatory with a second imager and extended cooling panels."),
    "/research/": ("/research/orbit.jpg",
        "Illustration of the CARTAN observatory in orbit around a globe traced with dots."),
    "/laboratory/upgrade/": ("/research/exchange.jpg",
        "Concept drawing of the service bay and removable module in the spacecraft upgrade study."),
}


def write_page_identity(site, origin, graph, hashes, route):
    """Give each standalone document the same project and creator identifiers."""
    path = site / route.lstrip("/") / "index.html"
    text = path.read_text()
    url = origin + route
    title = html.unescape(re.search(r"<title>(.*?)</title>", text)[1])
    description = html.unescape(re.search(r'<meta name="description" content="(.*?)"', text)[1])
    preview, label = PREVIEWS[route]
    image = origin + preview
    graph = json.loads(json.dumps(graph))
    graph["@graph"][-1].update({
        "@id": url + "#webpage", "url": url, "name": title, "description": description,
        "primaryImageOfPage": {"@type": "ImageObject", "url": image, "caption": label},
        "isPartOf": {"@id":origin + "/#website"},
    })
    ld = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    hashes.append("'sha256-" + base64.b64encode(sha256(ld.encode()).digest()).decode() + "'")
    extra = ['<link rel="canonical" href="' + url + '">',
             '<meta name="author" content="Daniel Wahnich">',
             '<script id="structured-data" type="application/ld+json">' + ld + '</script>']
    for key,value in {
        "og:type":"website", "og:url":url, "og:title":title, "og:description":description,
        "og:site_name":"CARTAN", "og:image":image, "og:image:width":"1200",
        "og:image:height":"630", "og:image:alt":label, "twitter:card":"summary_large_image",
        "twitter:title":title, "twitter:description":description, "twitter:image":image,
        "twitter:image:alt":label,
    }.items():
        attr = "property" if key.startswith("og:") else "name"
        extra.append(f'<meta {attr}="{key}" content="{html.escape(value,quote=True)}">')
    path.write_text(text.replace("</head>", "\n".join(extra) + "\n</head>"))


def offline_records(site):
    """No partial video, third-party URLs, legacy screens, fixtures or other app caches."""
    paths = {}
    for file in sorted(site.rglob("*")):
        if not file.is_file():
            continue
        rel = file.relative_to(site).as_posix()
        if rel in ("index.html", "research/index.html", "evolution/index.html"):
            url = "/" + rel[:-10]
        elif (file.parent == site and file.suffix in (".mjs", ".css", ".webmanifest")) or (
                rel.startswith(("evolution/", "research/", "assets/icons/"))
                and file.suffix in (".css", ".js", ".mjs", ".webp", ".png", ".svg")) or (
                rel.startswith("assets/cartan/cartan-hero-opening-") or rel in ("assets/cartan-home-mark.png", "assets/cartan-logo.png")):
            url = "/" + rel
        else:
            continue
        paths[url] = hash_file(file)
    return paths


def worker_source(site):
    files = offline_records(site)
    template = (HERE / "sw.js").read_text()
    table = json.dumps(files, sort_keys=True, separators=(",", ":"))
    version = sha256((template + table).encode()).hexdigest()[:24]
    return template.replace("CARTAN_PUBLIC_REVISION", version).replace("CARTAN_PUBLIC_FILES", table)


def extend(site, meta, graph, hashes):
    origin = meta["origin"]
    observatory(site)
    for route, (preview, _) in PREVIEWS.items():
        if route != "/evolution/":
            asset = Path(preview).name
            shutil.copyfile(HERE.parent / "research-page" / asset, site / preview.lstrip("/"))
        write_page_identity(site, origin, graph, hashes, route)
    # Browser tabs returning home through the prior SPA use the same destination.
    for document in sorted(site.rglob("*.html")):
        raw = document.read_text()
        if '<nav class="home-nav"' in raw:
            raw = entrance(raw)
        if document == site / "research/index.html":
            raw = raw.replace('href="/laboratory/upgrade/">Laboratory', 'href="/evolution/">Laboratory')
        if document in [site / p for p in ("index.html","research/index.html","evolution/index.html")]:
            raw = raw.replace("</head>", """<link rel="apple-touch-icon" sizes="180x180" href="/assets/icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-title" content="CARTAN">
<meta name="mobile-web-app-capable" content="yes">
<script type="module" src="/evolution/pwa.mjs"></script>
</head>""")
        document.write_text(raw)
    app = site / "app.mjs"
    before = "anchor.href = '/laboratory/upgrade/';"
    if app.read_text().count(before) != 1:
        raise ValueError("Review legacy navigation")
    app.write_text(app.read_text().replace(before,"anchor.href = '/evolution/';"))
    for src, name in (("icon-192.png", "cartan-192.png"), ("icon-512.png", "cartan-512.png"),
                      ("maskable-512.png", "cartan-maskable.png"), ("apple-touch-icon.png","apple-touch-icon.png")):
        shutil.copyfile(site / "laboratory/upgrade/icons" / src, site / "assets/icons" / name)
    shutil.copyfile(HERE / "site.webmanifest", site / "site.webmanifest")
    dates = {"/":"2026-12-15", "/research/":"2026-12-15", "/evolution/":"2026-12-15",
             "/laboratory/upgrade/":"2026-12-15"}
    routes = [r["path"] for r in meta["pages"].values()] + ["/evolution/", "/laboratory/upgrade/"]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for route in routes:
        date = "<lastmod>" + dates[route] + "</lastmod>" if route in dates else ""
        lines.append(f"<url><loc>{origin}{route}</loc>{date}</url>")
    (site / "sitemap.xml").write_text("\n".join(lines + ["</urlset>", ""]))
    info = site / "llms.txt"
    info.write_text(info.read_text().replace("## Pages", f"""## Start here

- [Research]({origin}/research/) explains the mission, analytical results and proposed ground test.
- [Orbital observatory]({origin}/evolution/) follows four proposed configurations. Its 3D geometry is an illustration.
- [Interruption budget]({origin}/laboratory/upgrade/) compares two branches of the constructed ECA-2 case.
- [Daniel Wahnich](https://danielwahnich.dev/work/cartan) wrote the project overview. Read the [source records](https://github.com/manfromnowhere143/cartan) for methods and assumptions.

## Pages"""))


def add_routes(routes):
    routes.extend([
        {"src": "/evolution", "status":308, "headers":{"Location":"/evolution/"}},
        {"src": r"/evolution/index\.html", "status":308, "headers":{"Location":"/evolution/"}},
        {"src": "/evolution/", "dest":"/evolution/index.html"},
        {"src": r"/cartan-sw\.js", "headers":{"Cache-Control":"no-cache, must-revalidate",
            "Service-Worker-Allowed":"/"}, "continue":True},
    ])


def verify(site, config, check, receipt):
    from html.parser import HTMLParser
    from urllib.parse import urlsplit
    from struct import unpack
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.nodes = []
        def handle_starttag(self, tag, attrs):
            self.nodes.append((tag, dict(attrs)))
    text = (site / "evolution/index.html").read_text()
    head = Links()
    head.feed(text)
    ids = [attrs["id"] for _,attrs in head.nodes if "id" in attrs]
    check("Unique scientific UI controls", len(set(ids)) == len(ids))
    origin = receipt["origin"]
    canonical = origin + "/evolution/"
    check("One evolution canonical", [a.get("href") for t,a in head.nodes if t=="link" and a.get("rel")=="canonical"] == [canonical])
    check("One visible study at startup", len([t for t,a in head.nodes if t=="section" and "hidden" not in a]) == 1)
    check("Evolution indexable", 'content="index,follow' in text and "noindex" not in text)
    check("Crawlable study link", 'href="/evolution/">Laboratory' in (site / "index.html").read_text())
    check("Preserved film front door", 'id="hero-video"' in (site / "index.html").read_text())
    check("Creator work linked", 'href="https://danielwahnich.dev/work/cartan"' in text)
    for tag,attrs in head.nodes:
        for attr in ("src","href","poster"):
            url = attrs.get(attr, "")
            if url.startswith("/"):
                check("Local study reference "+url,(site / urlsplit(url).path.lstrip("/")).exists())
    structured = re.search(r'<script id="structured-data" type="application/ld\+json">(.*?)</script>',text,re.S)[1]
    graph = json.loads(structured)["@graph"]
    check("Study scientific identity", graph[-1]["url"]==canonical and graph[-1]["about"]["@id"]==origin+"/#project")
    check("Shared Daniel identity",graph[-1]["author"]["@id"]=="https://danielwahnich.dev/#person")
    policy = config["routes"][0]["headers"]["Content-Security-Policy"]
    check("CSP allows only own workers", "worker-src 'self'" in policy and "unsafe-eval" not in policy)
    check("Authorized structured data", base64.b64encode(sha256(structured.encode()).digest()).decode() in policy)
    check("Exact scientific values",(site/"evolution/results.mjs").read_text()=="export default "+json.dumps(studies(),indent=2)+";\n")
    check("Runtime attribution",(site/"evolution/THREE-LICENSE.txt").read_bytes()==(THREE/"LICENSE").read_bytes())
    manifest = json.loads((site/"site.webmanifest").read_text())
    check("Root application",manifest["start_url"]==manifest["id"]==manifest["scope"]=="/" and manifest["display"]=="standalone")
    check("Maskable icon",any(icon["purpose"]=="maskable" for icon in manifest["icons"]))
    for icon in manifest["icons"]:
        size=unpack(">II",(site/icon["src"][1:]).read_bytes()[16:24])
        check("Native icon size "+icon["src"],icon["sizes"]=="%dx%d"%size)
    check("Exact worker generation",(site/"cartan-sw.js").read_text()==worker_source(site))
    offline=offline_records(site)
    check("Offline pages", {"/","/research/","/evolution/","/evolution/results.mjs"}.issubset(offline))
    check("Offline first-frame resources",all("/evolution/"+name in offline for name in
          ("entry-compact.webp","entry-wide.webp","framing.mjs")))
    check("Independent installed study and media",not any("/laboratory/" in k or k.endswith(".mp4") for k in offline))
    check("Offline cache bound",sum((site/name[1:]/"index.html" if name.endswith("/") else site/name[1:]).stat().st_size for name in offline)<5*1024**2)
    check("Ten distinct public routes",len(set(receipt["public_routes"]))==10)
    check("No source path leaks",all("/Users/" not in p.read_text() for p in (site/"evolution").glob("*.mjs")))
