from decimal import Decimal

import pytest

from expense_tracker.domain.budget import Budget, BudgetStatus
from expense_tracker.domain.category import Category
from expense_tracker.domain.errors import InvalidBudgetError


def test_budget_must_be_positive():
    with pytest.raises(InvalidBudgetError):
        Budget(Category.FOOD, Decimal("0"))


def test_status_ok_below_threshold():
    budget = Budget(Category.FOOD, Decimal("1000"))
    assert budget.status_for(Decimal("1")) == BudgetStatus.OK


def test_status_exceeded_above_100_percent():
    budget = Budget(Category.FOOD, Decimal("1000"))
    assert budget.status_for(Decimal("1001")) == BudgetStatus.EXCEEDED
