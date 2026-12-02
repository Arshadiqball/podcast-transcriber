import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podcast_transcriber as m
class T(unittest.TestCase):
    def test_groups(self):
        rows = m.chapters(["Topic: Intro", "Welcome", "Topic: News", "Markets"])
        self.assertEqual(rows[1]["lines"], ["Markets"])
    def test_no_topic(self):
        with self.assertRaises(ValueError):
            m.chapters(["just talking"])
    def test_blank_title(self):
        with self.assertRaises(ValueError):
            m.chapters(["Topic: "])
