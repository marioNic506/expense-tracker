from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from expense_tracker.domain.category import Category
from expense_tracker.domain.errors import InvalidBudgetError
from expense_tracker.domain.rules import ALERT_THRESHOLD_PERCENT


class BudgetStatus(Enum):
    OK = "OK"
    NEAR_LIMIT = "CERCA DEL LÍMITE"
    EXCEEDED = "EXCEDIDO"
    NO_BUDGET = "SIN PRESUPUESTO"


@dataclass(frozen=True)
class Budget:
    category: Category
    monthly_limit: Decimal

    def __post_init__(self) -> None:
        if self.monthly_limit <= 0:
            raise InvalidBudgetError("El presupuesto debe ser mayor que cero.")

    def status_for(self, spent: Decimal) -> BudgetStatus:
        if spent > self.monthly_limit:
            return BudgetStatus.EXCEEDED
        if spent * 100 >= self.monthly_limit * ALERT_THRESHOLD_PERCENT:
            return BudgetStatus.NEAR_LIMIT
        return BudgetStatus.OK
