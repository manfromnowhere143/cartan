"""Create latitude runs for a point globe from the public domain Natural Earth land polygons.

Usage: python3 frontend/qa/research-land.py ne_110m_land.zip > frontend/research-page/land.mjs
Source: https://naturalearth.s3.amazonaws.com/110m_physical/ne_110m_land.zip
The archive is a build-time reference only. Never requested by the page.
"""
from hashlib import sha256
from math import ceil, floor
from pathlib import Path
from struct import unpack_from
import sys
from zipfile import ZipFile

archive = Path(sys.argv[1])
assert sha256(archive.read_bytes()).hexdigest() == '1926c621afd6ac67c3f36639bb1236134a48d82226dc675d3e3df53d02d2a3de'
with ZipFile(archive) as source:
    data = source.read('ne_110m_land.shp')
# At a third degree per latitude, each ring has a short list of incoming
# and outgoing shorelines. Use a half-open crossing rule at shared vertices.
edges = [[] for _ in range(540)]
offset = 100
while offset < len(data):
    length, = unpack_from('>i', data, offset + 4)
    start = offset + 8
    shape, = unpack_from('<i', data, start)
    assert shape == 5
    count, points = unpack_from('<ii', data, start + 36)
    splits = [*unpack_from('<%di' % count, data, start+44), points]
    xy = [unpack_from('<dd', data, start + 44 + 4*count + i*16) for i in range(points)]
    for lo, hi in zip(splits, splits[1:]):
        for (x, y), (u, v) in zip(xy[lo:hi-1], xy[lo+1:hi]):
            if y == v:
                continue
            first = ceil((90 + min(y, v))*3 - .5)
            last = floor((90 + max(y, v))*3 - .5)
            for i in range(max(0,first), min(540,last+1)):
                lat = (i+.5)/3 - 90
                if lat < max(y, v):
                    edges[i].append(round(10*(x+(u-x)*(lat-y)/(v-y))))
    offset = start + length * 2
assert all(len(row)%2 == 0 for row in edges)
print('// Public domain Natural Earth 110m land v4.1.0. See qa/research-land.py.')
print('export const coast = [')
for row in edges:
    print('  [' + ','.join(map(str, sorted(row))) + '],')
print('];')
