from expense_tracker.application.ports import ExpenseRepository
from expense_tracker.domain.budget import Budget
from expense_tracker.domain.category import Category
from expense_tracker.domain.expense import Expense


class InMemoryExpenseRepository(ExpenseRepository):
    def __init__(self) -> None:
        self._expenses: list[Expense] = []
        self._budgets: dict[Category, Budget] = {}

    def add_expense(self, expense: Expense) -> None:
        self._expenses.append(expense)

    def list_expenses(
        self, year: int, month: int, category: Category | None = None
    ) -> list[Expense]:
        return [
            e
            for e in self._expenses
            if e.spent_on.year == year
            and e.spent_on.month == month
            and (category is None or e.category == category)
        ]

    def set_budget(self, budget: Budget) -> None:
        self._budgets[budget.category] = budget

    def get_budget(self, category: Category) -> Budget | None:
        return self._budgets.get(category)
