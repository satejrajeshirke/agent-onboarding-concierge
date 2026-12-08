import unittest
from onboard.mod import next_tasks
class T(unittest.TestCase):
    def test_n(self): self.assertEqual(next_tasks(["git"], ["git", "venv"]), ["venv"])
