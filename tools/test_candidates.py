import unittest
from candidates import candidate_rows


class CandidateTests(unittest.TestCase):
    def test_excludes_reviewed_alias_builtin_and_non_c(self):
        def header(name, status='candidate-not-validated', language='c-candidate', providers=None):
            return {'name': name, 'status': status, 'language_hint': language,
                    'builtin_header_providers': {'macos_arm64': providers or []}}
        manifest = {'frameworks': [
            {'framework': 'New', 'status': 'candidate', 'targets': {'macos_arm64': 'not-tested'},
             'headers': [header('B.h'), header('A.h'), header('Included.h'), header('Matrix.h'), header('Obj.h', language='objective-c-candidate')]},
            {'framework': 'Existing', 'status': 'candidate', 'targets': {'macos_arm64': 'builtin-module-present'}, 'headers': [header('A.h')]},
            {'framework': 'Alias', 'status': 'alias', 'targets': {'macos_arm64': 'alias-of-canonical'}, 'headers': []}],
            'standalone': {'headers': [header('z.h'), header('alias.h', status='alias'), header('existing.h', providers=['posix']), header('reviewed.h'), header('included.h'), header('matrix.h')]}}
        catalog = {'one': {'framework': 'New', 'header': 'A.h'}, 'two': {'framework': 'Library', 'header_root': 'sdk_include', 'header': 'reviewed.h'}}
        rows = candidate_rows(manifest, catalog, {'scopes': [{'name': 'New', 'included_headers': ['Included.h']}, {'name': 'Library', 'header_root': 'sdk_include', 'included_headers': ['included.h']}]}, {'scopes': [{'included_headers': ['System/Library/Frameworks/New.framework/Versions/A/Headers/Matrix.h', 'usr/include/matrix.h']}]})
        self.assertEqual([(row['root'], row['header']) for row in rows], [('framework', 'B.h'), ('standalone', 'z.h')])


if __name__ == '__main__':
    unittest.main()
