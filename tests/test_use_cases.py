from datetime import date
from decimal import Decimal

from expense_tracker.adapters.in_memory_repository import InMemoryExpenseRepository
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
from expense_tracker.domain.rules import ALERT_THRESHOLD_PERCENT, MAX_EXPENSE_AMOUNT

TODAY = date(2026, 12, 2)
LIMIT = MAX_EXPENSE_AMOUNT


def make():
    repo = InMemoryExpenseRepository()
    DefineBudget(repo).execute(DefineBudgetInput("alimentacion", LIMIT))
    return repo, RegisterExpense(repo, today=lambda: TODAY)


def register(use_case, amount, category="alimentacion", day=TODAY):
    return use_case.execute(RegisterExpenseInput(amount, category, day, "test"))


def test_expense_without_budget_has_no_alert():
    repo = InMemoryExpenseRepository()
    out = register(RegisterExpense(repo, lambda: TODAY), Decimal("50"))
    assert out.alert is None


def test_small_expense_has_no_alert():
    _, use_case = make()
    assert register(use_case, Decimal("1")).alert is None


def test_near_limit_alert_at_threshold():
    _, use_case = make()
    amount = LIMIT * ALERT_THRESHOLD_PERCENT / 100
    assert register(use_case, amount).alert == "CERCA DEL LÍMITE"


def test_exceeded_alert_and_expense_still_saved():
    repo, use_case = make()
    register(use_case, LIMIT)
    out = register(use_case, Decimal("1"))
    assert out.alert == "EXCEDIDO"
    assert len(repo.list_expenses(2026, 12)) == 2


def test_list_filters_by_category():
    repo, use_case = make()
    register(use_case, Decimal("5"), "alimentacion")
    register(use_case, Decimal("5"), "transporte")
    result = ListExpenses(repo).execute(ListExpensesInput(2026, 12, "transporte"))
    assert [e.category for e in result] == ["transporte"]


def test_summary_reports_status_per_category():
    repo, use_case = make()
    register(use_case, LIMIT)
    register(use_case, Decimal("1"))
    summary = MonthlySummary(repo).execute(MonthlySummaryInput(2026, 12))
    by_name = {c.category: c for c in summary.categories}
    assert by_name["alimentacion"].status == "EXCEDIDO"
    assert by_name["transporte"].status == "SIN PRESUPUESTO"
