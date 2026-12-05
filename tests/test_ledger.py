from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from foundry.ledger import Ledger


class LedgerTests(unittest.TestCase):
    def test_ledger_appends_in_order_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Ledger(Path(directory) / "ledger.sqlite")
            ledger.append("one", "evidence", {"value": 1})
            ledger.append("two", "routing", {"value": 2})
            self.assertEqual([entry.record_id for entry in ledger.entries()], ["one", "two"])
            with self.assertRaises(sqlite3.IntegrityError):
                ledger.append("one", "evidence", {"value": 99})
            self.assertEqual(ledger.entries()[0].payload, {"value": 1})
            ledger.close()
