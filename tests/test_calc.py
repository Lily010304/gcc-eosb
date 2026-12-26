import unittest, sys, os
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gccpay import calculate, years_of_service
from gccpay.text import statement

class Years(unittest.TestCase):
    def test_exact_years(self): self.assertEqual(years_of_service(date(2019,1,1), date(2024,1,1)), 5.0)
    def test_leap_start(self): self.assertEqual(years_of_service(date(2020,2,29), date(2021,3,1)), 1 + 1/365)
    def test_reversed(self):
        with self.assertRaises(ValueError): years_of_service(date(2024,1,1), date(2023,1,1))

class UAE(unittest.TestCase):
    def test_seven_years(self):
        r = calculate("AE", 7000, date(2019,1,1), date(2026,1,1))
        self.assertEqual(r["days"], 165); self.assertEqual(r["amount"], 38500.0)
    def test_first_five_match_published_example(self):
        self.assertEqual(calculate("AE", 7000, date(2019,1,1), date(2024,1,1))["amount"], 24500.0)
    def test_under_one_year(self): self.assertEqual(calculate("AE", 7000, date(2026,1,1), date(2026,9,1))["amount"], 0.0)
    def test_cap(self):
        r = calculate("AE", 10000, date(1980,1,1), date(2020,1,1)); self.assertTrue(r["capped"]); self.assertEqual(r["amount"], 240000.0)
    def test_resign_not_reduced(self):
        self.assertEqual(calculate("AE", 7000, date(2019,1,1), date(2026,1,1), "resign")["amount"], 38500.0)

class Kuwait(unittest.TestCase):
    def test_resign_two_years_nothing(self): self.assertEqual(calculate("KW", 600, date(2024,1,1), date(2026,1,1), "resign")["amount"], 0.0)
    def test_resign_three_years_half(self): self.assertEqual(calculate("KW", 600, date(2023,1,1), date(2026,1,1), "resign")["amount"], 519.231)
    def test_resign_eight_years_two_thirds(self): self.assertEqual(calculate("KW", 600, date(2018,1,1), date(2026,1,1), "resign")["amount"], 2538.462)
    def test_resign_ten_years_full(self): self.assertEqual(calculate("KW", 600, date(2016,1,1), date(2026,1,1), "resign")["factor"], 1.0)
    def test_terminate_four_years_full(self): self.assertEqual(calculate("KW", 600, date(2022,1,1), date(2026,1,1))["amount"], 1384.615)
    def test_cap_one_and_half_years(self):
        r = calculate("KW", 600, date(1980,1,1), date(2020,1,1)); self.assertEqual(r["amount"], 10800.0)

class Text(unittest.TestCase):
    def test_arabic(self): self.assertIn("مكافأة نهاية الخدمة", statement(calculate("KW", 600, date(2022,1,1), date(2026,1,1)), "ar"))
    def test_english_shows_steps(self): self.assertIn("daily wage", statement(calculate("AE", 7000, date(2019,1,1), date(2026,1,1))))
if __name__ == "__main__": unittest.main()
