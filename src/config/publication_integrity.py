"""Verify explicitly authorized editorial representations of frozen evidence.

Actual file/source hashes retain their usual meaning. These adapters are used
only when verifying a historical identity against the publication edition.
Importing this module performs no reads. The record and this module form part
of the versioned verification code; neither authorizes future edits.
"""
import ast
import hashlib
import json
from pathlib import Path

RECORD_PATH = 'docs/project/2026-12-23-publication-editorial-map.json'
RECORD_SHA256 = 'ec8b39f81f2fe3eb7444a8632bd8d856486180fae393a8de1f670b1010971159'


def _safe(root, path):
    root = Path(root).absolute()
    path = Path(path)
    if '..' in path.parts:
        raise ValueError('Parent traversal is not supported')
    path = path if path.is_absolute() else root / path
    try:
        relative = path.relative_to(root).as_posix()
    except ValueError as exc:
        raise ValueError('Editorial identity outside repository') from exc
    protected = ('data/data-prd', 'src/.notebooks', 'outputs/.exports',
                 'docs/.bachelor-thesis', 'docs/literature/.literature-source-files')
    if any(relative == p or relative.startswith(p + '/') for p in protected):
        raise ValueError('Protected editorial identity path')
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('Symlink editorial identity rejected')
    return path, relative


def _sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def _module_template_hash():
    tree = ast.parse(Path(__file__).read_text(encoding='utf-8'))
    pins = 0
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == 'RECORD_SHA256'):
            node.value = ast.Constant('EDITORIAL_RECORD_PIN')
            pins += 1
    if pins != 1:
        raise ValueError('Editorial verification pin definition changed')
    return hashlib.sha256(ast.dump(tree, include_attributes=False).encode()).hexdigest()


def _record(root):
    path, _ = _safe(root, RECORD_PATH)
    if not path.is_file():
        return None
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RECORD_SHA256:
        raise ValueError('Editorial identity record changed')
    record = json.loads(raw)
    if record.get('version') != 'publication-editorial-v1':
        raise ValueError('Unsupported editorial identity record')
    if record.get('verification_module_template_sha256') != _module_template_hash():
        raise ValueError('Editorial verification implementation changed')
    return record


def file_identity_matches(root, path, expected):
    """Accept actual bytes or this exact path's authorized historical identity."""
    path, relative = _safe(root, path)
    if not path.is_file():
        return False
    actual = _sha(path)
    if actual == expected:
        return True
    record = _record(root)
    entry = (record or {}).get('files', {}).get(relative, {})
    return (actual == entry.get('after_sha256')
            and expected == entry.get('before_sha256'))


def source_identity_matches(root, path, kind, actual, expected):
    """Source identities also require the exact authorized physical notebook."""
    path, relative = _safe(root, path)
    if actual == expected:
        return True
    record = _record(root)
    entry = (record or {}).get('files', {}).get(relative, {})
    identity = entry.get('identities', {}).get(kind, {})
    return (identity.get('after') == actual and identity.get('before') == expected
            and path.is_file() and _sha(path) == entry.get('after_sha256'))


def reviewed_digest(root, scope, actual, *, required=False):
    """Resolve one named, exact reviewed value; never normalize arbitrary hashes.

    Witness files must still have their authorized publication bytes. Unlisted
    values retain their actual identity, or fail when exact reuse is required.
    New publication metadata must continue to use actual hashes.
    """
    record = _record(root)
    entry = (record or {}).get('values', {}).get(scope, {})
    if entry.get('after') != actual:
        if required:
            raise ValueError('Unapproved source/value; reviewed evidence reuse rejected')
        return actual
    witnesses = entry.get('witnesses', [])
    if not witnesses:
        raise ValueError('Editorial identity has no witnesses')
    for relative in witnesses:
        path, key = _safe(root, relative)
        expected = record['files'].get(key, {}).get('after_sha256')
        if expected is None or not path.is_file() or _sha(path) != expected:
            raise ValueError('Editorial witness changed: ' + key)
    return entry['before']
