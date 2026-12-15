"""Make a single-file review copy of the observatory from a verified release."""

import argparse
from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import re

origin = "https://cartan.danielwahnich.dev"


def uri(raw, mime):
    return "data:" + mime + ";base64," + b64encode(raw).decode()


def embed(path, mime):
    return uri(path.read_bytes(), mime)


def portable(package):
    base = package / ".vercel/output/static"
    local = base / "evolution"
    meta = json.loads((package / "release-manifest.json").read_text())
    if not meta.get("evolution_release") or meta["origin"] != origin:
        raise ValueError("A CARTAN observatory package is required")
    assets = {p.relative_to(base).as_posix(): p for p in base.rglob("*") if p.is_file()}
    if assets.keys() != meta["files"].keys():
        raise ValueError("Package contents differ from the manifest")
    for name, path in assets.items():
        if (
            path.is_symlink()
            or sha256(path.read_bytes()).hexdigest() != meta["files"][name]["sha256"]
        ):
            raise ValueError("Package file changed: " + name)
    modules = sorted(
        p
        for p in assets.values()
        if p.parent == local and p.suffix in {".js", ".mjs"} and p.name != "pwa.mjs"
    )
    # Data modules use an import map. Local history uses fragments so that
    # navigating a saved file cannot change its file path or share a local URL.
    html = (local / "index.html").read_text()
    html = re.sub(
        r'  <noscript><link[^>]*></noscript>|<link rel="(manifest|apple-touch-icon)".*?>|<script type="module" src="/evolution/pwa.mjs"></script>',
        "",
        html,
    )
    css = (local / "study.css").read_text()
    for name in ["orbit-sky.webp", "limb.webp", "entry-compact.webp", "entry-wide.webp"]:
        css = css.replace(
            "url(" + name + ")", "url(" + embed(local / name, "image/webp") + ")"
        )
    html = html.replace(
        '<link rel="stylesheet" href="/evolution/study.css">',
        "<style>" + css + "</style>",
    )
    for fn, mime in [
        ("/assets/cartan-home-mark.png", "image/png"),
        ("/assets/icons/favicon.svg", "image/svg+xml"),
        ("/assets/cartan/cartan-hero-opening-720p.webp", "image/webp"),
        ("/evolution/orbit.webp", "image/webp"),
    ]:
        html = html.replace('"' + fn + '"', '"' + embed(base / fn[1:], mime) + '"')
    html = html.replace('href="/', 'href="' + origin + "/")
    data = {
        i: embed(
            local / ("orbit" + ("-" + str(i) if i else "") + ".webp"), "image/webp"
        )
        for i in range(4)
    }
    data["film"] = embed(
        base / "assets/cartan/cartan-hero-desktop-720p.mp4", "video/mp4"
    )
    imports = {"cartan/focus-presentation.mjs": embed(base / "focus-presentation.mjs", "text/javascript")}
    for p in modules:
        source = p.read_text().replace("'../focus-presentation.mjs'", "'cartan/focus-presentation.mjs'")
        for dep in modules:
            source = source.replace("'./" + dep.name + "'", "'cartan/" + dep.name + "'")
        if p.name == "study.mjs":
            source = source.replace(
                "decode(location.search)", "decode(location.hash.slice(1))"
            )
            source = re.sub(
                "  const url=next===.*?\n  if\\(location.pathname.*?return;",
                """  const url='#'+(next==='/'?'':next.slice(1));
  if(location.hash===url)return;""",
                source,
            )
            source = re.sub(
                "  const source=\\x27/evolution/orbit.*?;",
                """  const source=embedded[step];""",
                source,
            )
            source = re.sub(
                "  ui.video.src=.*?;", "  ui.video.src=embedded.film;", source
            )
            source = source.replace(
                "a.href='/laboratory/", "a.href='" + origin + "/laboratory/"
            )
            source = source.replace(
                "navigator.clipboard.writeText(location.href)",
                "navigator.clipboard.writeText(onlineStudy())",
            ).replace(
                "window.prompt('Copy this study link',location.href)",
                "window.prompt('Copy this study link',onlineStudy())",
            )
            source = (
                "const embedded=JSON.parse(document.querySelector('#media').textContent);\nconst onlineStudy=()=> '"
                + origin
                + "/evolution/'+(encode(s)==='/'?'':encode(s));\n"
                + source
            )
        imports["cartan/" + p.name] = uri(source.encode(), "text/javascript")
    html = html.replace(
        '<script type="module" src="/evolution/study.mjs"></script>',
        '<script type="importmap">'
        + json.dumps({"imports": imports})
        + '</script><script type="application/json" id="media">'
        + json.dumps(data)
        + '</script><script type="module">import "cartan/study.mjs"</script>',
    )
    html = html.replace(
        "</head>", "<!--\n" + (local / "THREE-LICENSE.txt").read_text() + "\n--></head>"
    )

    if (
        'src="/' in html
        or 'href="/' in html
        or 'id="media"' not in html
        or 'type="importmap"' not in html
    ):
        raise ValueError("Unresolved references in portable document")
    return html


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    if (
        args.destination.suffix.lower() != ".html"
        or args.destination.resolve().is_relative_to(args.package.resolve())
    ):
        raise SystemExit("Choose an HTML destination outside the release package")
    document = portable(args.package)
    args.destination.parent.mkdir(exist_ok=True, parents=True)
    with args.destination.open("x", encoding="utf-8") as out:
        out.write(document)
