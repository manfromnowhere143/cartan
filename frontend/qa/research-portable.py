"""Create a self-contained Research review from a verified CARTAN package."""
import argparse
from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import re

origin = 'https://cartan.danielwahnich.dev'


def data(content, mime):
    return 'data:' + mime + ';base64,' + b64encode(content).decode()


def render(package):
    static = package / '.vercel/output/static'
    meta = json.loads((package / 'release-manifest.json').read_text())
    assert meta['origin'] == origin and meta['evolution_release']

    def read(name):
        f = static / name
        content = f.read_bytes()
        if f.is_symlink() or sha256(content).hexdigest() != meta['files'][name]['sha256']:
            raise ValueError('Incorrect asset ' + name)
        return content

    html = read('research/index.html').decode()
    html = re.sub(r'<link rel="(apple-touch-icon|manifest|modulepreload)"[^>]*>|<script type="module" src="[^"]+"></script>', '', html)
    css = read('research/study.css').decode().replace('/evolution/orbit-sky.webp', data(read('evolution/orbit-sky.webp'), 'image/webp'))
    html = html.replace('<link rel="stylesheet" href="/research/study.css">', '<style>' + css + '</style>')
    for name, mime in [
        ('assets/cartan-home-mark.png', 'image/png'), ('assets/icons/favicon.svg', 'image/svg+xml'),
        ('assets/cartan/cartan-hero-opening-720p.webp', 'image/webp'), ('evolution/orbit-3.webp', 'image/webp')
    ]:
        html = html.replace('"/' + name + '"', '"' + data(read(name), mime) + '"')
    html = html.replace('href="/', 'href="' + origin + '/')
    modules = ['focus-presentation.mjs', 'research/study.mjs', 'research/inspect.mjs', 'research/globe.mjs', 'research/land.mjs',
               'evolution/scene.mjs', 'evolution/framing.mjs', 'evolution/observatory.mjs', 'evolution/three.module.js',
               'evolution/three.core.js', 'evolution/RoundedBoxGeometry.js', 'evolution/BufferGeometryUtils.js']
    entries = {}
    for name in modules:
        src = read(name).decode()
        for dep in modules:
            path = './' + Path(dep).name if Path(name).parent == Path(dep).parent else '../' + dep
            src = src.replace("'" + path + "'", "'cartan/" + dep + "'")
        if name == 'research/study.mjs':
            src = src.replace('location.href', '("'+origin+'/research/"+location.hash)')
            src = src.replace('film.hidden=!navigator.onLine', 'film.hidden=false')
            src = re.sub('    video.src=.*?;', "    video.src=document.querySelector('#film-data').textContent;", src)
        entries['cartan/' + name] = data(src.encode(), 'text/javascript')
    scripts = '<script type="importmap">'+json.dumps({'imports':entries})+'</script>'
    scripts += '<script type="application/octet-stream" id="film-data">'+data(read('assets/cartan/cartan-hero-desktop-720p.mp4'), 'video/mp4')+'</script>'
    scripts += '<script type="module">import "cartan/research/study.mjs";import "cartan/research/inspect.mjs";</script>'
    scripts += '<!--\n'+read('evolution/THREE-LICENSE.txt').decode()+'\n-->'
    if any(t in html for t in ['src="/','href="/','url(/','poster="/']):
        raise ValueError('Unresolved local references')
    return html.replace('</head>', scripts+'</head>')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package',type=Path)
    parser.add_argument('destination',type=Path)
    args = parser.parse_args()
    if args.destination.suffix != '.html' or args.destination.resolve().is_relative_to(args.package.resolve()):
        raise SystemExit('Choose an HTML file outside of the package')
    document = render(args.package)
    with args.destination.open('x', encoding='utf8') as f:
        f.write(document)
