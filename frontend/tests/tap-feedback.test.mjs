import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {test} from 'node:test';

const surfaces=[
  ['shared shell (home, legacy Laboratory and other editorials)', '../index.html', '/style.css', '../style.css'],
  ['Research', '../research-page/index.html', '/research/study.css', '../research-page/study.css'],
  ['upgrade Laboratory, including the offline entry', '../upgrade-lab/index.html', './lab.css', '../upgrade-lab/lab.css'],
];

for(const [name, html, publishedPath, css] of surfaces) {
  test(name+' inherits a transparent tap highlight but keeps press and keyboard feedback',()=>{
    const read=(path)=>readFileSync(new URL(path,import.meta.url),'utf8');
    assert.ok(read(html).includes(`href="${publishedPath}"`));
    const stylesheet=read(css);
    const root=stylesheet.match(/^html\{([^}]+)\}/m)?.[1]??'';
    assert.match(root,/(?:^|;)-webkit-tap-highlight-color:transparent(?:;|$)/);
    assert.match(stylesheet,/:where\(a\[href\],button:enabled,summary\):active\{[^}]*text-decoration:underline/);
    assert.match(stylesheet,/:focus-visible[^{}]*\{outline:2px solid/);
  });
}
