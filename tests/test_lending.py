import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from library.lending import LOAN_PERIOD_DAYS, MAX_LOANS_PER_MEMBER, Library, LendingError


class LendingTests(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.lib.add_member("m1")
        self.lib.add_member("m2")
        for b in ["b1", "b2", "b3", "b4"]:
            self.lib.add_book(b)
        self.today = date(2026, 1, 1)

    def test_borrow_sets_due_date(self):
        due = self.lib.borrow("m1", "b1", today=self.today)
        self.assertEqual(due, self.today + timedelta(days=LOAN_PERIOD_DAYS))

    def test_book_cannot_be_lent_twice(self):
        self.lib.borrow("m1", "b1", today=self.today)
        with self.assertRaises(LendingError):
            self.lib.borrow("m2", "b1", today=self.today)

    def test_member_loan_limit(self):
        for b in ["b1", "b2", "b3"][:MAX_LOANS_PER_MEMBER]:
            self.lib.borrow("m1", b, today=self.today)
        self.lib.add_book("b5")
        with self.assertRaises(LendingError):
            self.lib.borrow("m1", "b5", today=self.today)

    def test_return_frees_book(self):
        self.lib.borrow("m1", "b1", today=self.today)
        self.lib.return_book("b1")
        self.lib.borrow("m2", "b1", today=self.today)

    def test_unknown_member_rejected(self):
        with self.assertRaises(LendingError):
            self.lib.borrow("nobody", "b1", today=self.today)

    def test_overdue_loans_after_due_date(self):
        self.lib.borrow("m1", "b1", today=self.today)
        due = self.today + timedelta(days=LOAN_PERIOD_DAYS)
        self.assertEqual(self.lib.overdue_loans(today=due), [])
        self.assertEqual(self.lib.overdue_loans(today=due + timedelta(days=1)), ["b1"])

    def test_try_borrow_raises_loan_limit(self):
        for b in ["b1", "b2", "b3"]:
            self.lib.borrow("m1", b, today=self.today)
        self.lib.add_book("b5")
        with self.assertRaises(LendingError):
            self.lib.try_borrow("m1", "b5")


if __name__ == "__main__":
    unittest.main()