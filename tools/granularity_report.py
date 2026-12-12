#!/usr/bin/env python3
"""Count discovery rows and generated header evidence separately from representative runtime tests."""
import argparse
import json
from pathlib import Path
from header_identity import sdk_header_identity


def aggregate(manifest, matrix, coverage):
    framework_rows = [row for row in manifest['frameworks'] if row['status'] == 'candidate']
    candidates = {('framework', row['framework'], header['name']) for row in framework_rows for header in row['headers']
                  if header['status'] == 'candidate-not-validated'}
    candidates.update(('standalone', 'usr/include', header['name']) for header in manifest['standalone']['headers']
                      if header['status'] == 'candidate-not-validated')
    paths = {path for scope in matrix['scopes'] for path in scope['included_headers']}
    identities = {identity for path in paths if (identity := sdk_header_identity(path)) is not None}
    matched = identities & candidates
    return {
        'schema': 1,
        'target': matrix['target'],
        'scope': 'Discovery rows, generated included-header metadata, and representative runtime scopes are different units; no whole-SDK coverage percentage is implied',
        'discovery': {'candidate_framework_rows': len(framework_rows),
                      'framework_header_candidates': sum(row[0] == 'framework' for row in candidates),
                      'standalone_header_candidates': sum(row[0] == 'standalone' for row in candidates)},
        'generated_header_evidence': {'unique_included_header_paths': len(paths),
                                      'matched_framework_header_candidates': sum(row[0] == 'framework' for row in matched),
                                      'matched_standalone_header_candidates': sum(row[0] == 'standalone' for row in matched),
                                      'matched_framework_owners': len({row[1] for row in matched if row[0] == 'framework'}),
                                      'included_identities_not_matching_candidate_rows': len(identities - candidates),
                                      'included_paths_outside_identity_mapping': sum(sdk_header_identity(path) is None for path in paths)},
        'measured_scope_results': coverage['summary'],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    folder = Path('inventory')
    report = aggregate(*(json.loads((folder / name).read_text()) for name in ('sdk-27.2.json', 'link-macos_arm64.json', 'coverage.json')))
    output = folder / 'granularity.json'
    content = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.check:
        if output.read_text() != content:
            raise SystemExit('granularity.json is stale')
    else:
        output.write_text(content)
    print(content, end='')


if __name__ == '__main__':
    main()
