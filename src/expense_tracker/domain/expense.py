from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from expense_tracker.domain.category import Category
from expense_tracker.domain.errors import FutureDateError, InvalidAmountError
from expense_tracker.domain.rules import MAX_EXPENSE_AMOUNT


@dataclass(frozen=True)
class Expense:
    amount: Decimal
    category: Category
    spent_on: date
    description: str

    @classmethod
    def create(
        cls,
        amount: Decimal,
        category: Category,
        spent_on: date,
        description: str,
        today: date,
    ) -> "Expense":
        if amount <= 0:
            raise InvalidAmountError("El monto debe ser mayor que cero.")
        if amount > MAX_EXPENSE_AMOUNT:
            raise InvalidAmountError(
                f"El monto no puede superar {MAX_EXPENSE_AMOUNT} Bs por gasto."
            )
        if spent_on > today:
            raise FutureDateError("La fecha del gasto no puede ser futura.")
        return cls(amount, category, spent_on, description.strip())
