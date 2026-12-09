import tempfile
import unittest
from pathlib import Path
from inventory_sdk import framework_rows, platform_header_providers


class InventoryTests(unittest.TestCase):
    def test_public_inventory_stays_inside_scope(self):
        with tempfile.TemporaryDirectory() as temp:
            sdk = Path(temp)
            root = sdk / 'System' / 'Library' / 'Frameworks'
            headers = root / 'Visible.framework' / 'Headers'
            headers.mkdir(parents=True)
            (headers / 'C.h').write_text('int visible(void);')
            (headers / 'ObjC.h').write_text('@interface Foo')
            (headers / 'Private.h').write_text('private')
            (sdk / 'outside.h').write_text('outside')
            (headers / 'Outside.h').symlink_to(sdk / 'outside.h')
            (root / '_Internal.framework').mkdir()
            (root / 'Empty.framework' / 'Versions').mkdir(parents=True)
            secret = sdk / 'System' / 'Library' / 'PrivateFrameworks' / 'Secret.framework'
            secret.mkdir(parents=True)
            (root / 'Outside.framework').symlink_to(secret)
            nested = root / 'Visible.framework' / 'Frameworks' / 'Child.framework' / 'Headers'
            nested.mkdir(parents=True)
            (nested / 'Child.hpp').write_text('class Child {};')
            modules = root / 'Visible.framework' / 'Modules'
            modules.mkdir()
            (modules / 'module.modulemap').write_text('framework module Visible {}')
            (modules / 'private.modulemap').write_text('private module secret {}')
            rows = {r['framework']: r for r in framework_rows(root, {'macos_arm64': {'Visible'}, 'macos_x64': None})}
            self.assertNotIn('Secret', rows)
            self.assertNotIn('Empty', rows)
            self.assertEqual(rows['Outside']['status'], 'excluded')
            self.assertEqual(rows['_Internal']['status'], 'excluded')
            row = rows['Visible']
            self.assertEqual(row['targets'], {'macos_arm64': 'builtin-module-present', 'macos_x64': 'unsupported-by-toolchain'})
            self.assertEqual(row['module_maps'], ['module.modulemap'])
            h = {header['name']: header for header in row['headers']}
            self.assertEqual(h['C.h']['language_hint'], 'c-candidate')
            self.assertEqual(h['ObjC.h']['language_hint'], 'objective-c-candidate')
            self.assertEqual(h['Outside.h']['status'], 'excluded')
            self.assertEqual(h['Private.h']['status'], 'excluded')
            self.assertEqual(rows['Visible/Child']['headers'][0]['language_hint'], 'c++-candidate')
            self.assertNotIn(temp, str(rows))
            self.assertEqual(list(rows), [r['framework'] for r in framework_rows(root, {'macos_arm64': {'Visible'}, 'macos_x64': None})])


    def test_transitive_platform_provider_detection(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            manifest = home / 'klib/platform/macos_arm64/org.jetbrains.kotlin.native.platform.App/default/manifest'
            manifest.parent.mkdir(parents=True)
            manifest.write_text('includedHeaders=System/Library/Frameworks/Colors.framework/Versions/A/Headers/Colors.h System/Library/PrivateFrameworks/Secret.framework/Headers/Secret.h\n')
            providers = platform_header_providers(home)
            self.assertEqual(providers['macos_arm64'], {'Colors': {'App'}})
            root = home / 'SDK/Frameworks'
            header = root / 'Colors.framework/Headers/Colors.h'
            header.parent.mkdir(parents=True)
            header.write_text('int color(void);')
            row = framework_rows(root, {'macos_arm64': {'App'}, 'macos_x64': None}, providers)[0]
            self.assertEqual(row['targets']['macos_arm64'], 'builtin-transitive-header-present')
            self.assertEqual(row['builtin_header_providers']['macos_arm64'], ['App'])
            self.assertEqual(row['targets']['macos_x64'], 'unsupported-by-toolchain')


if __name__ == '__main__':
    unittest.main()
