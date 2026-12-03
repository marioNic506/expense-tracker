from abc import ABC, abstractmethod

from expense_tracker.domain.budget import Budget
from expense_tracker.domain.category import Category
from expense_tracker.domain.expense import Expense


class ExpenseRepository(ABC):
    @abstractmethod
    def add_expense(self, expense: Expense) -> None: ...

    @abstractmethod
    def list_expenses(
        self, year: int, month: int, category: Category | None = None
    ) -> list[Expense]: ...

    @abstractmethod
    def set_budget(self, budget: Budget) -> None: ...

    @abstractmethod
    def get_budget(self, category: Category) -> Budget | None: ...
