"""Editorial identity transfers use invented bytes and exact, pinned records."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[2] / 'src/config/publication_integrity.py'


class EditorialIdentityTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location('publication_integrity', MODULE)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.file = self.root / 'docs/example.md'
        self.file.parent.mkdir()
        self.file.write_bytes(b'Approved editorial text')
        self.actual = hashlib.sha256(self.file.read_bytes()).hexdigest()
        self.old = hashlib.sha256(b'Invented earlier representation').hexdigest()
        self.record = dict(version='publication-editorial-v1',
            verification_module_template_sha256=self.module._module_template_hash(), files={
            'docs/example.md': dict(before_sha256=self.old, after_sha256=self.actual,
                identities={'authored': dict(before='old-source', after='new-source')})},
            values={'invented.scope': dict(before='old-value', after='new-value',
                witnesses=['docs/example.md'])})
        self.registry = self.root / self.module.RECORD_PATH
        self.registry.parent.mkdir(parents=True, exist_ok=True)
        self.registry.write_text(json.dumps(self.record))
        self.pin = patch.object(self.module, 'RECORD_SHA256',
            hashlib.sha256(self.registry.read_bytes()).hexdigest())
        self.pin.start()
        self.addCleanup(self.pin.stop)

    def test_exact_authorized_transfer_keeps_actual_and_reviewed_identities_distinct(self):
        m = self.module
        self.assertTrue(m.file_identity_matches(self.root, self.file, self.actual))
        self.assertTrue(m.file_identity_matches(self.root, self.file, self.old))
        self.assertTrue(m.source_identity_matches(self.root, self.file, 'authored', 'new-source', 'old-source'))
        self.assertEqual(m.reviewed_digest(self.root, 'invented.scope', 'new-value'), 'old-value')
        self.assertEqual(hashlib.sha256(self.file.read_bytes()).hexdigest(), self.actual)

    def test_any_unlisted_edit_rejects_historical_identity(self):
        self.file.write_bytes(b'Unapproved value or text')
        self.assertFalse(self.module.file_identity_matches(self.root, self.file, self.old))
        self.assertFalse(self.module.source_identity_matches(self.root, self.file, 'authored', 'new-source', 'old-source'))
        with self.assertRaises(ValueError):
            self.module.reviewed_digest(self.root, 'invented.scope', 'new-value')

    def test_wrong_path_kind_or_digest_does_not_transfer(self):
        other = self.root / 'docs/other.md'
        other.write_bytes(self.file.read_bytes())
        self.assertFalse(self.module.file_identity_matches(self.root, other, self.old))
        self.assertFalse(self.module.source_identity_matches(self.root, self.file, 'library', 'new-source', 'old-source'))
        self.assertEqual(self.module.reviewed_digest(self.root, 'invented.scope', 'unlisted'), 'unlisted')
        with self.assertRaises(ValueError):
            self.module.reviewed_digest(self.root, 'invented.scope', 'unlisted', required=True)

    def test_registry_tamper_missing_registry_and_unsafe_paths_fail_closed(self):
        with self.assertRaises(ValueError):
            self.module.file_identity_matches(self.root, self.root / '../outside', self.old)
        with self.assertRaises(ValueError):
            self.module.file_identity_matches(self.root, self.root / 'data/data-prd/forbidden', self.old)
        self.registry.write_text('{}')
        with self.assertRaises(ValueError):
            self.module.file_identity_matches(self.root, self.file, self.old)
        self.registry.unlink()
        self.assertFalse(self.module.file_identity_matches(self.root, self.file, self.old))
        with self.assertRaises(ValueError):
            self.module.reviewed_digest(self.root, 'invented.scope', 'new-value', required=True)

    def test_symlink_cannot_substitute_an_approved_file(self):
        target = self.root / 'target'
        target.write_bytes(self.file.read_bytes())
        self.file.unlink()
        self.file.symlink_to(target)
        with self.assertRaises(ValueError):
            self.module.file_identity_matches(self.root, self.file, self.old)

    def test_verifier_source_change_is_rejected_by_the_pinned_template(self):
        altered = self.root / 'altered_verifier.py'
        altered.write_text(MODULE.read_text() + '\nUNAPPROVED = True\n')
        spec = importlib.util.spec_from_file_location('altered_verifier', altered)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with patch.object(module, 'RECORD_SHA256', self.module.RECORD_SHA256):
            with self.assertRaisesRegex(ValueError, 'implementation changed'):
                module.file_identity_matches(self.root, self.file, self.old)
