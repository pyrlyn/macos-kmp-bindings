import json
import tempfile
import unittest
from pathlib import Path
from coverage_report import aggregate


class CoverageTests(unittest.TestCase):
    def test_measured_statuses_are_not_overstated(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'pilot-results.json').write_text(json.dumps({'frameworks': [
                {'name': 'Existing', 'binding': 'platform.Existing', 'macos_arm64': 'representative-runtime-pass'},
                {'name': 'New', 'header': 'One.h', 'binding': 'Natigen cinterop', 'macos_arm64': 'generated-compiled-linked-representative-runtime-pass'},
                {'name': 'Blocked', 'binding': 'Natigen cinterop', 'macos_arm64': 'generated-compiled-linked-runtime-blocked'},
                {'name': 'Declaration', 'binding': 'Natigen cinterop', 'macos_arm64': 'generated-compiled-linked-declaration-only'},
            ]}))
            counts = aggregate(root)['summary']
            self.assertEqual(counts['reviewed_scopes'], 4)
            self.assertEqual(counts['representative_runtime_pass'], 2)
            self.assertEqual(counts['generated_runtime_pass'], 1)
            self.assertEqual(counts['reused_runtime_pass'], 1)
            self.assertEqual(counts['runtime_blocked'], 1)
            self.assertEqual(counts['declaration_only'], 1)


if __name__ == '__main__':
    unittest.main()
