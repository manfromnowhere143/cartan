"""Content identity for the existing static builder; no publication authority."""
import hashlib
import json
from pathlib import Path
import platform
import subprocess

EXCLUDED = {'qa', 'tests', 'docs', '__pycache__', 'node_modules', '.git'}
EXTENSIONS = {'.py', '.mjs', '.js', '.html', '.css', '.json', '.webmanifest',
              '.png', '.jpg', '.jpeg', '.svg', '.webp', '.mp4'}


def identity(value):
    raw = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def source_snapshot(frontend):
    frontend = frontend.resolve()
    root = frontend.parent
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    dirty = bool(subprocess.check_output(['git', 'status', '--porcelain', '--untracked-files=all'], cwd=root))
    files = {}
    for path in sorted(frontend.rglob('*')):
        relative = path.relative_to(frontend)
        if any(part in EXCLUDED for part in relative.parts) or path.suffix not in EXTENSIONS:
            continue
        if path.is_symlink():
            raise ValueError(f'Build source must not be a symlink: {relative}')
        if path.is_file():
            data = path.read_bytes()
            files['frontend/' + relative.as_posix()] = {
                'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    return {'base_commit': head, 'source_commit': None if dirty else head,
            'worktree_state': 'dirty' if dirty else 'clean',
            'input_scope': 'frontend build/runtime/assets; excludes docs, tests and QA',
            'inputs': files, 'inputs_sha256': identity(files)}


def toolchain():
    return {'python': platform.python_version(),
            'node': subprocess.check_output(['node', '--version'], text=True).strip()}


def seal(receipt, source, options):
    routes = receipt['pages'] + (['/laboratory/upgrade/'] if options['upgrade_preview'] else [])
    if options.get('evolution_release'): routes.append('/evolution/')
    receipt.update(schema='cartan.release.v2', source=source, build_options=options,
                   toolchain=toolchain(), public_routes=routes,
                   route_manifest_sha256=identity({'routes': routes, 'config_sha256': receipt['config_sha256']}))
    receipt['build_id'] = identity(receipt)
    return receipt


def verify_identity(receipt, frontend):
    if receipt.get('schema') != 'cartan.release.v2':
        raise ValueError('Source-bound release v2 required; historical manifests remain historical')
    body = {key: value for key, value in receipt.items() if key != 'build_id'}
    if receipt.get('build_id') != identity(body):
        raise ValueError('Release identity does not match its contents')
    source = receipt['source']
    if source != source_snapshot(frontend):
        raise ValueError('Current source identity differs from the built input set')
    options = receipt['build_options']
    expected = {'upgrade_preview', 'laboratory_release', 'research_release'}
    if receipt.get('evolution_release'):
        expected.add('evolution_release')
        if not all(options.values()):
            raise ValueError('Evolution requires the complete research release')
    if set(options) != expected or any(type(v) is not bool for v in options.values()):
        raise ValueError('Invalid build options')
    routes = receipt['pages'] + (['/laboratory/upgrade/'] if options['upgrade_preview'] else [])
    if options.get('evolution_release'): routes.append('/evolution/')
    if receipt['public_routes'] != routes or receipt['route_manifest_sha256'] != identity(
            {'routes': routes, 'config_sha256': receipt['config_sha256']}):
        raise ValueError('Route identity differs')
    if source['worktree_state'] == 'dirty' and source['source_commit'] is not None:
        raise ValueError('Dirty inputs cannot claim a clean source commit')
    return True
