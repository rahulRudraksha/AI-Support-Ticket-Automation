import json
import tempfile
import unittest
from pathlib import Path

from app import load_tickets, save_results


class AppFileHandlingTests(unittest.TestCase):
    def test_load_tickets_reads_a_non_empty_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "tickets.json"
            path.write_text(
                json.dumps([{"ticket_id": "TKT-1"}]),
                encoding="utf-8",
            )

            self.assertEqual(load_tickets(path), [{"ticket_id": "TKT-1"}])

    def test_save_results_creates_parent_directory_and_serializes_models(self):
        class FakeResult:
            def model_dump(self):
                return {"ticket_id": "TKT-1"}

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "output" / "results.json"

            saved_path = save_results([FakeResult()], path)

            self.assertEqual(saved_path, path)
            self.assertEqual(
                json.loads(path.read_text(encoding="utf-8")),
                [{"ticket_id": "TKT-1"}],
            )


if __name__ == "__main__":
    unittest.main()
