from datetime import date
from decimal import Decimal

from expense_tracker.domain.budget import Budget
from expense_tracker.domain.category import Category
from expense_tracker.domain.expense import Expense
from expense_tracker.infrastructure.sqlite_repository import SqliteExpenseRepository


def test_expenses_survive_reopening_database(tmp_path):
    db = str(tmp_path / "test.db")
    expense = Expense(Decimal("25.50"), Category.FOOD, date(2026, 12, 1), "lunch")
    SqliteExpenseRepository(db).add_expense(expense)

    reopened = SqliteExpenseRepository(db)
    assert reopened.list_expenses(2026, 12) == [expense]


def test_budget_is_persisted_and_updated(tmp_path):
    db = str(tmp_path / "test.db")
    repo = SqliteExpenseRepository(db)
    repo.set_budget(Budget(Category.FOOD, Decimal("100")))
    repo.set_budget(Budget(Category.FOOD, Decimal("200")))
    budget = SqliteExpenseRepository(db).get_budget(Category.FOOD)
    assert budget is not None
    assert budget.monthly_limit == 200
