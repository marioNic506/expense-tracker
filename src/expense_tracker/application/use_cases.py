from collections.abc import Callable
from datetime import date
from decimal import Decimal

from expense_tracker.application.dto import (
    BudgetOutput,
    CategorySummary,
    DefineBudgetInput,
    ExpenseOutput,
    ListExpensesInput,
    MonthlySummaryInput,
    MonthlySummaryOutput,
    RegisterExpenseInput,
)
from expense_tracker.application.ports import ExpenseRepository
from expense_tracker.domain.budget import Budget, BudgetStatus
from expense_tracker.domain.category import Category
from expense_tracker.domain.expense import Expense

ZERO = Decimal("0")


def _to_output(expense: Expense, alert: str | None = None) -> ExpenseOutput:
    return ExpenseOutput(
        expense.amount,
        expense.category.value,
        expense.spent_on,
        expense.description,
        alert,
    )


class DefineBudget:
    def __init__(self, repository: ExpenseRepository) -> None:
        self._repository = repository

    def execute(self, data: DefineBudgetInput) -> BudgetOutput:
        category = Category.parse(data.category)
        budget = Budget(category, data.monthly_limit)
        self._repository.set_budget(budget)
        return BudgetOutput(category.value, budget.monthly_limit)


class RegisterExpense:
    def __init__(
        self,
        repository: ExpenseRepository,
        today: Callable[[], date] = date.today,
    ) -> None:
        self._repository = repository
        self._today = today

    def execute(self, data: RegisterExpenseInput) -> ExpenseOutput:
        category = Category.parse(data.category)
        expense = Expense.create(
            data.amount, category, data.spent_on, data.description, self._today()
        )
        self._repository.add_expense(expense)

        alert = None
        budget = self._repository.get_budget(category)
        if budget is not None:
            month_expenses = self._repository.list_expenses(
                expense.spent_on.year, expense.spent_on.month, category
            )
            total = sum((e.amount for e in month_expenses), ZERO)
            status = budget.status_for(total)
            if status in (BudgetStatus.EXCEEDED, BudgetStatus.NEAR_LIMIT):
                alert = status.value
        return _to_output(expense, alert)


class ListExpenses:
    def __init__(self, repository: ExpenseRepository) -> None:
        self._repository = repository

    def execute(self, data: ListExpensesInput) -> list[ExpenseOutput]:
        category = Category.parse(data.category) if data.category else None
        expenses = self._repository.list_expenses(data.year, data.month, category)
        return [_to_output(e) for e in expenses]


class MonthlySummary:
    def __init__(self, repository: ExpenseRepository) -> None:
        self._repository = repository

    def execute(self, data: MonthlySummaryInput) -> MonthlySummaryOutput:
        items = []
        for category in Category:
            expenses = self._repository.list_expenses(data.year, data.month, category)
            spent = sum((e.amount for e in expenses), ZERO)
            budget = self._repository.get_budget(category)
            if budget is None:
                status = BudgetStatus.NO_BUDGET.value
                items.append(CategorySummary(category.value, spent, None, None, status))
            else:
                items.append(
                    CategorySummary(
                        category.value,
                        spent,
                        budget.monthly_limit,
                        budget.monthly_limit - spent,
                        budget.status_for(spent).value,
                    )
                )
        return MonthlySummaryOutput(data.year, data.month, items)
