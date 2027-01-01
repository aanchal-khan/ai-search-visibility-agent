import unittest

from scorecard import build, changes, load

W1, W2 = load("sample/week_1.csv"), load("sample/week_2.csv")


class ScorecardTests(unittest.TestCase):
    def test_unchecked_questions_do_not_count(self):
        self.assertIn("| Questions that mention Saffron Lane | 3 of 5 |", build(W2, "Saffron Lane"))

    def test_changes_ignore_questions_not_checked_both_weeks(self):
        won, lost = changes(W2, W1)
        self.assertEqual(won, ["Which Dubai cafes roast their own beans?"])
        self.assertEqual(lost, ["Where can I buy coffee beans online in the UAE?"])

    def test_brand_is_not_its_own_rival(self):
        self.assertNotIn("- Saffron Lane:", build(W2, "Saffron Lane"))


if __name__ == "__main__":
    unittest.main()
