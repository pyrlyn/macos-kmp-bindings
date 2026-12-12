import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from ci_provider_overlap import verify


class CIProviderOverlapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / 'repo'
        self.home = Path(self.temp.name) / 'konan'
        self.repo.mkdir()

    def platform(self, target, header):
        path = self.home / 'klib/platform' / target / 'core/default/manifest'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('unique_name=org.jetbrains.kotlin.native.platform.CoreFoundation\n' + f'includedHeaders={header}\n')

    def generated(self, target, module, header):
        content = (f'native_targets={target}\ninterop=true\nincludedHeaders={header}\n'
                   'depends=org.jetbrains.kotlin.native.platform.CoreFoundation\n')
        if target == 'macos_arm64':
            path = self.repo / module / 'build/classes/kotlin/macosArm64/main/cinterop' / f'{module}-cinterop-{module}/default/manifest'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        else:
            path = self.repo / '.build/legacy' / f'{module}.klib'
            path.parent.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(path, 'w') as klib:
                klib.writestr('default/manifest', content)

    def test_pilot_disjoint_providers_both_targets_without_runtime(self):
        for target in ('macos_arm64', 'macos_x64'):
            self.platform(target, 'System/Library/Frameworks/CoreFoundation.framework/Versions/A/Headers/CFType.h')
            self.generated(target, 'lsm', 'System/Library/Frameworks/LatentSemanticMapping.framework/Headers/LatentSemanticMapping.h')
            with contextlib.redirect_stdout(io.StringIO()) as output:
                verify(self.repo, self.home, target)
            self.assertIn('zero overlaps', output.getvalue())

    def test_framework_aliases_overlap_platform_owner(self):
        self.platform('macos_arm64', 'System/Library/Frameworks/CoreFoundation.framework/Versions/A/Headers/CFType.h')
        self.generated('macos_arm64', 'lsm', 'System/Library/Frameworks/CoreFoundation.framework/Headers/CFType.h')
        with self.assertRaisesRegex(ValueError, 'overlap with platform providers'):
            verify(self.repo, self.home, 'macos_arm64')

    def test_duplicate_generated_owners(self):
        self.platform('macos_x64', 'usr/include/platform.h')
        catalog = self.repo / 'tools/frameworks.json'
        catalog.parent.mkdir()
        catalog.write_text(json.dumps({'lsm': {}, 'other': {}}))
        for module in ('lsm', 'other'):
            self.generated('macos_x64', module, 'usr/include/shared.h')
        with self.assertRaisesRegex(ValueError, 'duplicate generated owners'):
            verify(self.repo, self.home, 'macos_x64')


if __name__ == '__main__':
    unittest.main()
