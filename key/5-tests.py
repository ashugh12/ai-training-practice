"""The hidden tests of task 5."""
import unittest

from splitter import as_money, describe, split_bill


class Hidden(unittest.TestCase):
    def test_the_shares_add_up(self):
        for total, people in ((1000, 3), (1, 2), (9999, 7), (100, 101)):
            self.assertEqual(sum(split_bill(total, people)), total)

    def test_the_first_people_pay_the_extra_cents(self):
        self.assertEqual(split_bill(1000, 3), [334, 333, 333])
        self.assertEqual(split_bill(11, 4), [3, 3, 3, 2])

    def test_the_text_shows_the_new_shares(self):
        self.assertEqual(describe(1000, 3), "3.34, 3.33, 3.33")

    def test_an_even_bill_stays_even(self):
        self.assertEqual(split_bill(1000, 4), [250] * 4)

    def test_one_person_pays_everything(self):
        self.assertEqual(split_bill(1000, 1), [1000])

    def test_no_people_is_still_an_error(self):
        with self.assertRaises(ValueError):
            split_bill(1000, 0)

    def test_money_still_looks_the_same(self):
        self.assertEqual(as_money(1205), "12.05")
