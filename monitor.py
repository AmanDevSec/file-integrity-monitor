import argparse
import hashlib
import json
from pathlib import Path


def snapshot(directory):
    root = Path(directory)
    if not root.is_dir():
        raise ValueError('Directory does not exist')
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink() or not path.is_file():
            continue
        digest = hashlib.sha256()
        with path.open('rb') as f:
            for block in iter(lambda: f.read(65536), b''):
                digest.update(block)
        result[path.relative_to(root).as_posix()] = digest.hexdigest()
    return result


def compare(before, after):
    return {'added': sorted(after.keys()-before.keys()),
            'removed': sorted(before.keys()-after.keys()),
            'modified': sorted(k for k in before.keys() & after.keys() if before[k] != after[k])}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Local SHA-256 file integrity check')
    p.add_argument('mode', choices=['baseline','check'])
    p.add_argument('directory', type=Path)
    p.add_argument('baseline', type=Path)
    a = p.parse_args()
    if a.baseline.resolve().is_relative_to(a.directory.resolve()):
        p.error('Store the baseline outside the monitored directory')
    current = snapshot(a.directory)
    if a.mode == 'baseline':
        if a.baseline.exists():
            p.error('Baseline already exists; choose a new filename')
        a.baseline.write_text(json.dumps(current, indent=2), encoding='utf-8')
        print(f'Saved {len(current)} hashes')
    else:
        changes = compare(json.loads(a.baseline.read_text(encoding='utf-8')), current)
        print(json.dumps(changes, indent=2))
        raise SystemExit(int(any(changes.values())))
