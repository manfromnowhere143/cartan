"""Negative controls for the source, routes, bytes and portable package path."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

FRONTEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FRONTEND / 'release'))
import source_identity
import verify_package


class ReleaseIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='cartan-release-test-')
        cls.package = Path(cls.temp.name) / 'package'
        subprocess.run([sys.executable, str(FRONTEND / 'release/build_site.py'), str(cls.package),
                        '--research-release'], check=True, capture_output=True, timeout=30)
        cls.manifest = json.loads((cls.package / 'release-manifest.json').read_text())

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_real_package_accepts_relative_and_resolved_paths(self):
        relative = Path(os.path.relpath(self.package, Path.cwd()))
        self.assertEqual(verify_package.verify(relative), verify_package.verify(self.package.resolve()))

    def test_manifest_change_fails_before_asserting_source(self):
        receipt = copy.deepcopy(self.manifest)
        receipt['toolchain']['node'] = 'fabricated'
        with self.assertRaisesRegex(ValueError, 'Release identity'):
            source_identity.verify_identity(receipt, FRONTEND)

    def test_changed_input_and_false_clean_commit_fail(self):
        for mutate in ('input', 'clean'):
            with self.subTest(mutate=mutate):
                receipt = copy.deepcopy(self.manifest)
                if mutate == 'input':
                    receipt['source']['inputs']['frontend/index.html']['sha256'] = '0' * 64
                else:
                    receipt['source']['worktree_state'] = 'clean'
                    receipt['source']['source_commit'] = '0' * 40
                receipt['build_id'] = source_identity.identity({k: v for k, v in receipt.items() if k != 'build_id'})
                with self.assertRaisesRegex(ValueError, 'Current source'):
                    source_identity.verify_identity(receipt, FRONTEND)

    def test_resigned_route_drift_fails(self):
        receipt = copy.deepcopy(self.manifest)
        receipt['public_routes'].remove('/research/')
        receipt['build_id'] = source_identity.identity({k: v for k, v in receipt.items() if k != 'build_id'})
        with self.assertRaisesRegex(ValueError, 'Route identity'):
            source_identity.verify_identity(receipt, FRONTEND)

    def test_modified_asset_and_routing_config_fail(self):
        for relative in ('.vercel/output/static/research/study.mjs', '.vercel/output/config.json'):
            path = self.package / relative
            original = path.read_bytes()
            try:
                path.write_bytes(original + b' ')
                with self.assertRaises(AssertionError):
                    verify_package.verify(self.package)
            finally:
                path.write_bytes(original)

    def test_unknown_file_is_not_silently_packaged(self):
        extra = self.package / '.vercel/output/static/unreviewed.txt'
        try:
            extra.write_text('not in the manifest')
            with self.assertRaisesRegex(AssertionError, 'allowlist'):
                verify_package.verify(self.package)
        finally:
            extra.unlink()

    def test_dirty_build_cannot_acquire_a_commit_by_sealing(self):
        receipt = copy.deepcopy(self.manifest)
        with patch.object(source_identity, 'source_snapshot', return_value=receipt['source']):
            receipt['source']['worktree_state'] = 'dirty'
            receipt['source']['source_commit'] = receipt['source']['base_commit']
            receipt['build_id'] = source_identity.identity({k: v for k, v in receipt.items() if k != 'build_id'})
            with self.assertRaisesRegex(ValueError, 'Dirty inputs'):
                source_identity.verify_identity(receipt, FRONTEND)


if __name__ == '__main__':
    unittest.main()
