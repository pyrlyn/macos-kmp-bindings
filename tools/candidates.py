#!/usr/bin/env python3
"""List deterministic, unreviewed C header candidates. Does not generate bindings."""
import argparse
import json
from pathlib import Path
from header_identity import sdk_header_identity


def candidate_rows(manifest, catalog, coverage, link_matrix=None):
    framework_headers = {(item['framework'], header) for item in catalog.values() if item.get('header_root') != 'sdk_include' for header in item.get('headers', [item['header']])}
    standalone_headers = {header for item in catalog.values() if item.get('header_root') == 'sdk_include' for header in item.get('headers', [item['header']])}
    for scope in coverage['scopes']:
        for header in scope.get('included_headers', []):
            if scope.get('header_root') == 'sdk_include':
                standalone_headers.add(header)
            else:
                framework_headers.add((scope['name'], header))
    # The measured KLIB inventory prevents re-generating a transitive included header.
    for scope in (link_matrix or {}).get('scopes', []):
        for path in scope.get('included_headers', []):
            identity = sdk_header_identity(path)
            if identity is None:
                continue
            kind, owner, header = identity
            if kind == 'standalone':
                standalone_headers.add(header)
            else:
                framework_headers.add((owner, header))
    rows = []
    for framework in manifest['frameworks']:
        if framework['status'] != 'candidate' or framework['targets']['macos_arm64'] != 'not-tested':
            continue
        for header in framework['headers']:
            key = (framework['framework'], header['name'])
            if header['status'] == 'candidate-not-validated' and header.get('language_hint') == 'c-candidate' and key not in framework_headers:
                rows.append({'root': 'framework', 'scope': key[0], 'header': key[1], 'status': 'needs-review'})
    for header in manifest['standalone']['headers']:
        if (header['status'] == 'candidate-not-validated' and header.get('language_hint') == 'c-candidate'
                and not header['builtin_header_providers']['macos_arm64'] and header['name'] not in standalone_headers):
            rows.append({'root': 'standalone', 'scope': 'usr/include', 'header': header['name'], 'status': 'needs-review'})
    return sorted(rows, key=lambda row: (row['root'], row['scope'], row['header']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', choices=('framework', 'standalone', 'all'), default='all')
    parser.add_argument('--prefix', default='')
    parser.add_argument('--limit', type=int, default=20)
    args = parser.parse_args()
    manifest = json.loads(Path('inventory/sdk-27.2.json').read_text())
    catalog = json.loads(Path('tools/frameworks.json').read_text())
    coverage = json.loads(Path('inventory/coverage.json').read_text())
    matrix_path = Path('inventory/link-macos_arm64.json')
    matrix = json.loads(matrix_path.read_text()) if matrix_path.is_file() else None
    rows = candidate_rows(manifest, catalog, coverage, matrix)
    filtered = [row for row in rows if (args.root == 'all' or row['root'] == args.root)
                and (not args.prefix or row['scope'].startswith(args.prefix) or row['header'].startswith(args.prefix))]
    result = {'scope': 'Discovery only; requires public API, availability, provider and safety review before generation',
              'totals': {root: sum(row['root'] == root for row in rows) for root in ('framework', 'standalone')},
              'matching': len(filtered), 'candidates': filtered[:max(0, args.limit)]}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
