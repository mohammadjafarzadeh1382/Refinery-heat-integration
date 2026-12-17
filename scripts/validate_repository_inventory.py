#!/usr/bin/env python3
"""Validate the internal consistency of a dated Git-tree inventory snapshot."""
from __future__ import annotations
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / 'research-management' / 'inventory'
FILES = INV / 'REPOSITORY-FILE-INVENTORY-2026-12-17.csv'
DIRS = INV / 'REPOSITORY-DIRECTORY-INVENTORY-2026-12-17.csv'
SUMMARY = INV / 'REPOSITORY-INVENTORY-SUMMARY-2026-12-17.json'

def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open('r', encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))

def main() -> int:
    files = read_csv(FILES)
    directories = read_csv(DIRS)
    summary = json.loads(SUMMARY.read_text(encoding='utf-8'))
    required_file = {'path','bytes','git_blob_sha','extension','top_level_directory','content_kind','duplicate_group'}
    required_dir = {'directory_path','descendant_file_count','descendant_bytes','immediate_subdirectory_count','immediate_file_count'}
    if not files or not required_file.issubset(files[0]):
        raise ValueError('File inventory schema missing required columns.')
    if not directories or not required_dir.issubset(directories[0]):
        raise ValueError('Directory inventory schema missing required columns.')
    paths = [r['path'] for r in files]
    dir_paths = [r['directory_path'] for r in directories]
    if len(paths) != len(set(paths)): raise ValueError('Duplicate file paths found.')
    if len(dir_paths) != len(set(dir_paths)): raise ValueError('Duplicate directory paths found.')
    sha_re = re.compile(r'^[0-9a-f]{40}$')
    kinds = Counter(); total_bytes = 0; dup = defaultdict(set)
    for row in files:
        n = int(row['bytes'])
        if n < 0: raise ValueError('Negative size: ' + row['path'])
        if not sha_re.fullmatch(row['git_blob_sha']): raise ValueError('Invalid blob SHA: ' + row['path'])
        if row['content_kind'] not in {'text','binary','ambiguous'}: raise ValueError('Invalid content kind.')
        total_bytes += n; kinds[row['content_kind']] += 1
        if row['duplicate_group']: dup[row['duplicate_group']].add(row['git_blob_sha'])
    if any(len(x) != 1 for x in dup.values()): raise ValueError('Duplicate group contains different blob SHAs.')
    if len(files) != summary['tracked_file_count']: raise ValueError('File count mismatch.')
    if len(directories) != summary['tracked_directory_count']: raise ValueError('Directory count mismatch.')
    if total_bytes != summary['tracked_bytes']: raise ValueError('Byte total mismatch.')
    if dict(kinds) != summary['content_kind_counts']: raise ValueError('Content-kind count mismatch.')
    if len(dup) != summary['duplicate_group_count']: raise ValueError('Duplicate-group count mismatch.')
    print(f'PASS: {len(files)} files, {len(directories)} directories, {total_bytes} bytes, {len(dup)} exact duplicate groups.')
    print('Content classification:', dict(kinds))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
