import tempfile
import unittest
from pathlib import Path

import storage


class StorageTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp) / "tasks.json"
            task = storage.add_task("Check logs", store)
            self.assertEqual(task["id"], 1)
            self.assertEqual(len(storage.list_tasks(show_all=False, path=store)), 1)

            self.assertTrue(storage.complete_task(1, store))
            self.assertEqual(len(storage.list_tasks(show_all=False, path=store)), 0)

            self.assertTrue(storage.remove_task(1, store))
            self.assertEqual(len(storage.list_tasks(show_all=True, path=store)), 0)


if __name__ == "__main__":
    unittest.main()
