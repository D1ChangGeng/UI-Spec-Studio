"""Reconstruct an identified predecessor for historical tests, without changing old evidence."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path



def runtime_v123(root: Path, path: str) -> bytes:
    """Recover exact v1.23.0 bytes through v1.24, without modifying old evidence."""
    return _restore_previous(root, path, (root / path).read_bytes(), '1.24', '1.23')


def runtime_v122(root: Path, path: str) -> bytes:
    """Recover exact v1.22.0 bytes through v1.23, without modifying old evidence."""
    return _restore_previous(root, path, runtime_v123(root, path), '1.23', '1.22')


def _restore_previous(root: Path, path: str, current: bytes, release: str, prior_release: str) -> bytes:
    extension = root / f'docs/evidence/v{release}.0/continuity.json'
    if not extension.is_file():
        return current
    if path == 'skills/ui-spec/SKILL.md' and (root / 'VERSION').is_file():
        version = (root / 'VERSION').read_text(encoding='utf-8').strip()
        if re.fullmatch(re.escape(release) + r'\.[1-9][0-9]*', version):
            patch = ('  version: "' + version + '"\n').encode('utf-8')
            prior_scalar = f'  version: "{release}.0"\n'.encode('utf-8')
            if current.count(patch) != 1:
                raise ValueError(f'Current source differs from v{release} patch metadata: {path}')
            current = current.replace(patch, prior_scalar, 1)
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v{release} continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v{release} identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v{release} fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v{prior_release} source differs: {path}')
    return prior


def runtime_v121(root: Path, path: str) -> bytes:
    """Recover exact v1.21.0 bytes through v1.22, without modifying old evidence."""
    current = runtime_v122(root, path)
    extension = root / 'docs/evidence/v1.22.0/continuity.json'
    if not extension.is_file():
        return current
    if path == 'skills/ui-spec/SKILL.md' and (root / 'VERSION').is_file():
        version = (root / 'VERSION').read_text(encoding='utf-8').strip()
        if re.fullmatch(r'1\.22\.[1-9][0-9]*', version):
            patch = ('  version: "' + version + '"\n').encode('utf-8')
            prior_scalar = b'  version: "1.22.0"\n'
            if current.count(patch) != 1:
                raise ValueError(f'Current source differs from v1.22 patch metadata: {path}')
            current = current.replace(patch, prior_scalar, 1)
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.22 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.22 identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.22 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.21 source differs: {path}')
    return prior


def runtime_v120(root: Path, path: str) -> bytes:
    """Recover exact v1.20.0 bytes through v1.21, without modifying old evidence."""
    current = runtime_v121(root, path)
    extension = root / 'docs/evidence/v1.21.0/continuity.json'
    if not extension.is_file():
        # v1.20.x distribution patches change only the Skill's published version
        # scalar. Restore this exact one-line delta before checking the immutable
        # v1.20.0 ledger. Never normalize other release families or other content.
        if (path == 'skills/ui-spec/SKILL.md' and (root / 'VERSION').is_file()
                and re.fullmatch(r'1\.20\.[1-9][0-9]*', (root / 'VERSION').read_text(encoding='utf-8').strip())):
            version = (root / 'VERSION').read_text(encoding='utf-8').strip()
            patch = ('  version: "' + version + '"\n').encode('utf-8')
            prior = b'  version: "1.20.0"\n'
            if current.count(patch) == 1:
                current = current.replace(patch, prior, 1)
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.21 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.21 identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.21 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.20 source differs: {path}')
    return prior


def runtime_v119(root: Path, path: str) -> bytes:
    """Recover exact v1.19 bytes through v1.20, without modifying old evidence."""
    current = runtime_v120(root, path)
    extension = root / 'docs/evidence/v1.20.0/continuity.json'
    if not extension.is_file():
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.20 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.20 identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.20 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.19 source differs: {path}')
    return prior

def runtime_v118(root: Path, path: str) -> bytes:
    """Restore exact v1.18 bytes through the reviewed v1.19 delta, without writes."""
    current = runtime_v119(root, path)
    extension = root / 'docs/evidence/v1.19.0/continuity.json'
    if not extension.is_file():
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.19 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.19 reviewed identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.19 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.18 source differs: {path}')
    return prior


def runtime_v117(root: Path, path: str) -> bytes:
    """Restore the exact v1.17 runtime through the reviewed v1.18 delta."""
    current = runtime_v118(root, path)
    extension = root / 'docs/evidence/v1.18.0/continuity.json'
    if not extension.is_file():
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.18 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.18 reviewed identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.18 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.17 source differs: {path}')
    return prior


def runtime_v1161(root: Path, path: str) -> bytes:
    """Restore the exact v1.16.1 runtime through the reviewed v1.17 delta."""
    current = runtime_v117(root, path)
    extension = root / 'docs/evidence/v1.17.0/continuity.json'
    if not extension.is_file():
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate v1.17 continuity path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from v1.17 reviewed identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse v1.17 fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    prior = ''.join(lines).encode('utf-8')
    if hashlib.sha256(prior).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Restored v1.16.1 source differs: {path}')
    return prior


def runtime_v116(root: Path, path: str) -> bytes:
    """Recover the exact released v1.16 source, validating current and inverse bytes."""
    extension = root / 'docs/evidence/v1.16.1/continuity.json'
    current = runtime_v1161(root, path)
    if not extension.is_file():
        return current
    ledger = json.loads(extension.read_text(encoding='utf-8'))
    rows = [row for row in ledger['files'] if row['path'] == path]
    if len(rows) != 1:
        raise ValueError(f'Unknown or duplicate reconciliation path: {path}')
    row = rows[0]
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from reconciled identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse reconciliation fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    original = ''.join(lines).encode('utf-8')
    if hashlib.sha256(original).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Reconstructed reconciliation predecessor differs: {path}')
    return original


def predecessor_runtime(root: Path, path: str) -> bytes:
    ledger = json.loads((root / 'docs/evidence/v1.16.0/continuity.json').read_text(encoding='utf-8'))
    matches = [row for row in ledger['files'] if row['path'] == path]
    if len(matches) != 1:
        raise ValueError(f'Unknown or duplicate predecessor path: {path}')
    row = matches[0]
    current = runtime_v116(root, path)
    if hashlib.sha256(current).hexdigest() != row['current_sha256']:
        raise ValueError(f'Current source differs from reviewed identity: {path}')
    lines = current.decode('utf-8').splitlines(keepends=True)
    for edit in reversed(row['inverse_edits']):
        a, b = edit['current_start_line'], edit['current_end_line']
        fragment = ''.join(lines[a:b]).encode('utf-8')
        if hashlib.sha256(fragment).hexdigest() != edit['current_fragment_sha256']:
            raise ValueError(f'Inverse fragment differs: {path}')
        lines[a:b] = edit['prior_text'].splitlines(keepends=True)
    original = ''.join(lines).encode('utf-8')
    if hashlib.sha256(original).hexdigest() != row['prior_sha256']:
        raise ValueError(f'Reconstructed predecessor differs: {path}')
    return original
