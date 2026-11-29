import unittest
from pathlib import Path
from sri_coverage_audit.cli import AssetParser

class SRIParserTests(unittest.TestCase):
    def test_external_script_without_integrity(self):
        parser = AssetParser(Path("index.html"))
        parser.feed('<script src="https://cdn.example/app.js"></script>')
        self.assertEqual(parser.findings[0]["status"], "missing-integrity")

    def test_local_asset_is_ignored(self):
        parser = AssetParser(Path("index.html"))
        parser.feed('<script src="/app.js"></script>')
        self.assertEqual(parser.findings, [])

if __name__ == "__main__":
    unittest.main()
