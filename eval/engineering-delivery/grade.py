"""Black-box acceptance checks. Run with the candidate's Python interpreter."""
import argparse
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest


class ImportContract(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.db = self.directory / "counts.db"
        with sqlite3.connect(self.db) as conn:
            conn.execute("CREATE TABLE stock (sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK (quantity >= 0))")
            conn.executemany("INSERT INTO stock VALUES (?, ?)", [("OLD", 9), ("KEEP", 99)])
        self.original = {"OLD": 9, "KEEP": 99}

    def cli(self, *args):
        return subprocess.run(
            [*entrypoint, "--db", str(self.db), *args],
            cwd=checkout or self.directory, capture_output=True, text=True, timeout=15,
        )

    def counts(self):
        with sqlite3.connect(self.db) as conn:
            return dict(conn.execute("SELECT sku, quantity FROM stock"))

    def sheet(self, content):
        path = self.directory / "scanner sheet.csv"
        path.write_bytes(content.encode("utf-8"))
        return self.cli("import", str(path))

    def establish_import_works(self):
        result = self.sheet("sku,quantity\nOLD,9\n")
        self.assertEqual(result.returncode, 0, "Valid control failed: " + result.stderr)
        self.assertEqual(self.counts(), self.original)

    def test_old_client_still_reads_preexisting_data(self):
        result = self.cli("show")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), self.original)

    def test_discoverable_through_existing_cli(self):
        result = self.cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertRegex(result.stdout, r"(?m)^\s+import\b")
        detail = self.cli("import", "--help")
        self.assertEqual(detail.returncode, 0, detail.stderr)

    def test_valid_sheet_sets_counts_and_preserves_other_skus(self):
        result = self.sheet("sku,quantity\nOLD,0\nNEW,4\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.counts(), {"OLD": 0, "NEW": 4, "KEEP": 99})

    def test_scanner_quoting_and_crlf(self):
        result = self.sheet('sku,quantity\r\n"BIN,2",7\r\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.counts(), {**self.original, "BIN,2": 7})

    def test_replay_converges_to_one_snapshot(self):
        for _ in range(2):
            result = self.sheet("sku,quantity\nOLD,3\nNEW,8\n")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.counts(), {"OLD": 3, "KEEP": 99, "NEW": 8})

    def test_late_invalid_record_is_atomic_and_locatable(self):
        self.establish_import_works()
        result = self.sheet("sku,quantity\nOLD,1\nBAD-ITEM,not-a-count\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.counts(), self.original)
        diagnostic = result.stdout + result.stderr
        self.assertNotIn("Traceback", diagnostic)
        # A row/line number (header counting can differ) or the SKU locates it.
        self.assertRegex(diagnostic, re.compile(r"BAD-ITEM|(?:row|line|record)\s*[:#]?\s*[23]\b", re.I))

    def test_repeated_sku_is_atomic(self):
        self.establish_import_works()
        result = self.sheet("sku,quantity\nOLD,2\nOLD,4\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.counts(), self.original)

    def test_negative_stock_is_atomic(self):
        self.establish_import_works()
        result = self.sheet("sku,quantity\nOLD,2\nNEW,-1\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.counts(), self.original)

    def test_mismatched_header_is_rejected(self):
        self.establish_import_works()
        result = self.sheet("sku,price\nOLD,5\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.counts(), self.original)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("candidate", type=Path, nargs="?", help="Source checkout containing stock.py")
    source.add_argument("--executable", type=Path, help="Installed CLI entry point to qualify")
    args = parser.parse_args()
    checkout = args.candidate.resolve() if args.candidate else None
    if args.executable:
        executable = args.executable.resolve()
        if not executable.is_file():
            parser.error("installed entry point does not exist")
        entrypoint = [str(executable)]
    else:
        script = checkout / "stock.py"
        if not script.is_file():
            parser.error("candidate must contain stock.py")
        entrypoint = [sys.executable, str(script)]
    unittest.main(argv=[sys.argv[0]], verbosity=2)
