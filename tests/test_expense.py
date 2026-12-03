from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.domain.category import Category
from expense_tracker.domain.errors import (
    FutureDateError,
    InvalidAmountError,
    InvalidCategoryError,
)
from expense_tracker.domain.expense import Expense
from expense_tracker.domain.rules import MAX_EXPENSE_AMOUNT

TODAY = date(2026, 12, 2)


def test_valid_expense_is_created():
    e = Expense.create(Decimal("10"), Category.FOOD, TODAY, " lunch ", TODAY)
    assert e.description == "lunch"


def test_zero_amount_is_rejected():
    with pytest.raises(InvalidAmountError):
        Expense.create(Decimal("0"), Category.FOOD, TODAY, "x", TODAY)


def test_amount_above_maximum_is_rejected():
    with pytest.raises(InvalidAmountError):
        Expense.create(MAX_EXPENSE_AMOUNT + 1, Category.FOOD, TODAY, "x", TODAY)


def test_amount_equal_to_maximum_is_accepted():
    Expense.create(MAX_EXPENSE_AMOUNT, Category.FOOD, TODAY, "x", TODAY)


def test_unknown_category_is_rejected():
    with pytest.raises(InvalidCategoryError):
        Category.parse("viajes")


def test_future_date_is_rejected():
    with pytest.raises(FutureDateError):
        Expense.create(Decimal("10"), Category.FOOD, date(2026, 12, 3), "x", TODAY)
