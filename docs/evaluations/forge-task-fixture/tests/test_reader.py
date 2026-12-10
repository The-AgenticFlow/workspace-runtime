import unittest

from tabletool.reader import load_rows


class ReaderTests(unittest.TestCase):
    def test_existing_values(self):
        self.assertEqual(load_rows('name,score\nAda,7\n'), [{'name': 'Ada', 'score': '7'}])

    def test_empty_file(self):
        self.assertEqual(load_rows(''), [])
