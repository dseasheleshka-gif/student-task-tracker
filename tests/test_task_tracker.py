import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import task_tracker


class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_path = Path(self.temp_dir.name) / "tasks.json"
        self.path_patcher = patch.object(task_tracker, "DATA_FILE", self.data_path)
        self.path_patcher.start()

    def tearDown(self):
        self.path_patcher.stop()
        self.temp_dir.cleanup()

    def test_add_task_saves_new_task(self):
        task = task_tracker.add_task("Read chapter 1")
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Read chapter 1")
        self.assertFalse(task["done"])
        self.assertEqual(task_tracker.list_tasks(), [task])

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            task_tracker.add_task("   ")

    def test_complete_task_marks_it_done(self):
        task = task_tracker.add_task("Finish homework")
        completed = task_tracker.complete_task(task["id"])
        self.assertTrue(completed["done"])

    def test_missing_task_raises_error(self):
        with self.assertRaises(KeyError):
            task_tracker.complete_task(999)


if __name__ == "__main__":
    unittest.main()
