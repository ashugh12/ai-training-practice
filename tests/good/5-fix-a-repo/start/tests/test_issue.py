import unittest

from splitter import split_bill


class Issue(unittest.TestCase):
    def test_shares_add_up(self):
        self.assertEqual(sum(split_bill(1000, 3)), 1000)
