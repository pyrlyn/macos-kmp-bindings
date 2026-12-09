import unittest
from granularity_report import aggregate


class GranularityTests(unittest.TestCase):
    def test_deduplicates_headers_and_does_not_claim_runtime_coverage(self):
        manifest = {'frameworks': [{'framework': 'Outer/Inner', 'status': 'candidate', 'headers': [
            {'name': 'One.h', 'status': 'candidate-not-validated'}, {'name': 'Excluded.h', 'status': 'excluded'}]}],
            'standalone': {'headers': [{'name': 'two.h', 'status': 'candidate-not-validated'}]}}
        paths = ['System/Library/Frameworks/Outer.framework/Versions/A/Frameworks/Inner.framework/Versions/A/Headers/One.h',
                 'usr/include/two.h', 'usr/include/two.h', 'usr/include/missing.h']
        matrix = {'target': 'macos_arm64', 'scopes': [{'included_headers': paths}]}
        report = aggregate(manifest, matrix, {'summary': {'representative_runtime_pass': 1}})
        evidence = report['generated_header_evidence']
        self.assertEqual(evidence['unique_included_header_paths'], 3)
        self.assertEqual(evidence['matched_framework_header_candidates'], 1)
        self.assertEqual(evidence['matched_standalone_header_candidates'], 1)
        self.assertEqual(evidence['included_identities_not_matching_candidate_rows'], 1)
        self.assertEqual(report['measured_scope_results']['representative_runtime_pass'], 1)


if __name__ == '__main__':
    unittest.main()
