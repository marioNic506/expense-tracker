import sqlite3
from contextlib import closing
from datetime import date
from decimal import Decimal

from expense_tracker.application.ports import ExpenseRepository
from expense_tracker.domain.budget import Budget
from expense_tracker.domain.category import Category
from expense_tracker.domain.expense import Expense


class SqliteExpenseRepository(ExpenseRepository):
    def __init__(self, db_path: str) -> None:
        self._db_path = db_path
        with closing(sqlite3.connect(db_path)) as conn, conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS expenses ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, amount TEXT NOT NULL, "
                "category TEXT NOT NULL, spent_on TEXT NOT NULL, "
                "description TEXT NOT NULL)"
            )
            conn.execute(
                "CREATE TABLE IF NOT EXISTS budgets ("
                "category TEXT PRIMARY KEY, monthly_limit TEXT NOT NULL)"
            )

    def add_expense(self, expense: Expense) -> None:
        with closing(sqlite3.connect(self._db_path)) as conn, conn:
            conn.execute(
                "INSERT INTO expenses (amount, category, spent_on, description) "
                "VALUES (?, ?, ?, ?)",
                (
                    str(expense.amount),
                    expense.category.value,
                    expense.spent_on.isoformat(),
                    expense.description,
                ),
            )

    def list_expenses(
        self, year: int, month: int, category: Category | None = None
    ) -> list[Expense]:
        query = (
            "SELECT amount, category, spent_on, description FROM expenses "
            "WHERE substr(spent_on, 1, 7) = ?"
        )
        params: list[str] = [f"{year:04d}-{month:02d}"]
        if category is not None:
            query += " AND category = ?"
            params.append(category.value)
        query += " ORDER BY spent_on, id"
        with closing(sqlite3.connect(self._db_path)) as conn:
            rows = conn.execute(query, params).fetchall()
        return [
            Expense(
                Decimal(amount),
                Category.parse(cat),
                date.fromisoformat(spent_on),
                description,
            )
            for amount, cat, spent_on, description in rows
        ]

    def set_budget(self, budget: Budget) -> None:
        with closing(sqlite3.connect(self._db_path)) as conn, conn:
            conn.execute(
                "INSERT INTO budgets (category, monthly_limit) VALUES (?, ?) "
                "ON CONFLICT(category) DO UPDATE SET "
                "monthly_limit = excluded.monthly_limit",
                (budget.category.value, str(budget.monthly_limit)),
            )

    def get_budget(self, category: Category) -> Budget | None:
        with closing(sqlite3.connect(self._db_path)) as conn:
            row = conn.execute(
                "SELECT monthly_limit FROM budgets WHERE category = ?",
                (category.value,),
            ).fetchone()
        return Budget(category, Decimal(row[0])) if row else None
