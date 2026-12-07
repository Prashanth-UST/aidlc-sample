from datetime import date, timedelta

MAX_LOANS_PER_MEMBER = 3
LOAN_PERIOD_DAYS = 14


class LendingError(Exception):
    """Raised when a lending rule is violated."""


class Library:
    def __init__(self):
        self.members = set()
        self.books = set()
        # book_id -> {"member_id": str, "due": date}
        self.loans = {}

    def add_member(self, member_id):
        self.members.add(member_id)

    def add_book(self, book_id):
        self.books.add(book_id)

    def loans_for(self, member_id):
        return [b for b, loan in self.loans.items() if loan["member_id"] == member_id]

    def borrow(self, member_id, book_id, today=None):
        today = today or date.today()
        if member_id not in self.members:
            raise LendingError(f"Unknown member: {member_id}")
        if book_id not in self.books:
            raise LendingError(f"Unknown book: {book_id}")
        if book_id in self.loans:
            raise LendingError(f"Book {book_id} is already on loan")
        if len(self.loans_for(member_id)) >= MAX_LOANS_PER_MEMBER:
            raise LendingError(f"Member {member_id} has reached the loan limit")
        due = today + timedelta(days=LOAN_PERIOD_DAYS)
        self.loans[book_id] = {"member_id": member_id, "due": due}
        return due

    def return_book(self, book_id):
        if book_id not in self.loans:
            raise LendingError(f"Book {book_id} is not on loan")
        del self.loans[book_id]

    def overdue_loans(self, today=None):
        today = today or date.today()
        return [b for b, loan in self.loans.items() if loan["due"] < today]

    def try_borrow(self, member_id, book_id):
        try:
            return self.borrow(member_id, book_id)
        except Exception:
            pass