from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class DefineBudgetInput:
    category: str
    monthly_limit: Decimal


@dataclass(frozen=True)
class BudgetOutput:
    category: str
    monthly_limit: Decimal


@dataclass(frozen=True)
class RegisterExpenseInput:
    amount: Decimal
    category: str
    spent_on: date
    description: str


@dataclass(frozen=True)
class ExpenseOutput:
    amount: Decimal
    category: str
    spent_on: date
    description: str
    alert: str | None = None


@dataclass(frozen=True)
class ListExpensesInput:
    year: int
    month: int
    category: str | None = None


@dataclass(frozen=True)
class MonthlySummaryInput:
    year: int
    month: int


@dataclass(frozen=True)
class CategorySummary:
    category: str
    spent: Decimal
    budget: Decimal | None
    remaining: Decimal | None
    status: str


@dataclass(frozen=True)
class MonthlySummaryOutput:
    year: int
    month: int
    categories: list[CategorySummary]
