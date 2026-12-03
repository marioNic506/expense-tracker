from collections.abc import Callable
from datetime import date
from decimal import Decimal, InvalidOperation

from expense_tracker.adapters.presenters import Presenter
from expense_tracker.application.dto import (
    DefineBudgetInput,
    ListExpensesInput,
    MonthlySummaryInput,
    RegisterExpenseInput,
)
from expense_tracker.application.use_cases import (
    DefineBudget,
    ListExpenses,
    MonthlySummary,
    RegisterExpense,
)
from expense_tracker.domain.errors import DomainError


class InputError(Exception):
    pass


def _decimal(text: str) -> Decimal:
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise InputError(f"'{text}' no es un monto válido.") from exc
    if not value.is_finite():
        raise InputError(f"'{text}' no es un monto válido.")
    return value


def _date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise InputError(f"'{text}' no es una fecha válida (use AAAA-MM-DD).") from exc


def _month(text: str) -> tuple[int, int]:
    try:
        year_text, month_text = text.split("-")
        year, month = int(year_text), int(month_text)
        if not 1 <= month <= 12:
            raise ValueError
    except ValueError as exc:
        raise InputError(f"'{text}' no es un mes válido (use AAAA-MM).") from exc
    return year, month


class ExpenseController:
    def __init__(
        self,
        define_budget: DefineBudget,
        register_expense: RegisterExpense,
        list_expenses: ListExpenses,
        monthly_summary: MonthlySummary,
        presenter: Presenter,
    ) -> None:
        self._define_budget = define_budget
        self._register_expense = register_expense
        self._list_expenses = list_expenses
        self._monthly_summary = monthly_summary
        self._presenter = presenter

    def _run(self, action: Callable[[], str]) -> str:
        try:
            return action()
        except (DomainError, InputError) as exc:
            return self._presenter.error(str(exc))

    def set_budget(self, category: str, amount: str) -> str:
        def action() -> str:
            data = DefineBudgetInput(category, _decimal(amount))
            return self._presenter.budget(self._define_budget.execute(data))

        return self._run(action)

    def add_expense(
        self, amount: str, category: str, spent_on: str, description: str
    ) -> str:
        def action() -> str:
            data = RegisterExpenseInput(
                _decimal(amount), category, _date(spent_on), description
            )
            return self._presenter.expense(self._register_expense.execute(data))

        return self._run(action)

    def list_expenses(self, month: str, category: str | None = None) -> str:
        def action() -> str:
            year, month_number = _month(month)
            data = ListExpensesInput(year, month_number, category)
            return self._presenter.expenses(self._list_expenses.execute(data))

        return self._run(action)

    def summary(self, month: str) -> str:
        def action() -> str:
            year, month_number = _month(month)
            data = MonthlySummaryInput(year, month_number)
            return self._presenter.summary(self._monthly_summary.execute(data))

        return self._run(action)
