#!/usr/bin/env python3
"""Check each generated KLIB target and actual linked sample imports, without claiming runtime."""
import argparse
import json
import subprocess
import zipfile
from pathlib import Path

TARGETS = ('macos_arm64', 'macos_x64')


def manifest_fields(content):
    return dict(line.split('=', 1) for line in content.splitlines() if '=' in line)


def verify_scope(module, item, fields, imported, target):
    if fields.get('native_targets') != target or fields.get('interop') != 'true':
        raise ValueError(f'{module}: missing generated cinterop for {target}')
    included = fields.get('includedHeaders', '').split()
    if not included or any(h.startswith('/') for h in included):
        raise ValueError(f'{module}: missing or non-portable included-header evidence')
    expected = item.get('link_symbols', [])
    if not expected:
        raise ValueError(f'{module}: no representative link symbols specified')
    missing = sorted(symbol for symbol in expected if f'_{symbol}' not in imported)
    if missing:
        raise ValueError(f'{module}: missing sample native imports {missing}')
    return {'module': module, 'included_headers': included, 'native_imports': expected,
            'status': 'generated-compiled-linked', 'runtime': 'not-assessed-by-this-matrix'}


def read_scope_manifest(root, module, target):
    if target == 'macos_arm64':
        path = root / module / 'build/classes/kotlin/macosArm64/main/cinterop' / f'{module}-cinterop-{module}/default/manifest'
        return path.read_text()
    with zipfile.ZipFile(root / '.build/legacy' / f'{module}.klib') as library:
        return library.read('default/manifest').decode()


def verify(root, target):
    catalog = json.loads((root / 'tools/frameworks.json').read_text())
    binary = root / ('sample/build/bin/macosArm64/debugExecutable/sample.kexe' if target == 'macos_arm64' else '.build/legacy/sample.kexe')
    architecture = subprocess.check_output(['xcrun', 'lipo', '-archs', str(binary)], text=True).strip()
    if architecture != {'macos_arm64': 'arm64', 'macos_x64': 'x86_64'}[target]:
        raise ValueError(f'sample architecture mismatch: {architecture}')
    imported = {line.split()[-1] for line in subprocess.check_output(['xcrun', 'nm', '-u', str(binary)], text=True).splitlines() if line.strip()}
    rows = [verify_scope(module, item, manifest_fields(read_scope_manifest(root, module, target)), imported, target)
            for module, item in sorted(catalog.items())]
    return {'schema': 1, 'target': target, 'scope': 'Representative compile/link evidence only, separate from semantic runtime tests',
            'generated_scopes': len(rows), 'native_imports': sum(len(row['native_imports']) for row in rows), 'scopes': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', choices=TARGETS, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    report = verify(root, args.target)
    content = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.check:
        if args.output.read_text() != content:
            raise SystemExit('link matrix is stale')
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(content)
    print(f"PASS {args.target}: {report['generated_scopes']} generated scopes, {report['native_imports']} actual native imports")


if __name__ == '__main__':
    main()
