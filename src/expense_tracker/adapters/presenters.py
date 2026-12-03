import json
from abc import ABC, abstractmethod
from dataclasses import asdict

from expense_tracker.application.dto import (
    BudgetOutput,
    ExpenseOutput,
    MonthlySummaryOutput,
)


class Presenter(ABC):
    @abstractmethod
    def budget(self, output: BudgetOutput) -> str: ...

    @abstractmethod
    def expense(self, output: ExpenseOutput) -> str: ...

    @abstractmethod
    def expenses(self, outputs: list[ExpenseOutput]) -> str: ...

    @abstractmethod
    def summary(self, output: MonthlySummaryOutput) -> str: ...

    @abstractmethod
    def error(self, message: str) -> str: ...


class TextPresenter(Presenter):
    def __init__(self, author: str) -> None:
        self._header = f"=== Control de gastos personales - {author} ==="

    def budget(self, output: BudgetOutput) -> str:
        return (
            f"{self._header}\nPresupuesto de '{output.category}' definido en "
            f"{output.monthly_limit} Bs por mes."
        )

    def expense(self, output: ExpenseOutput) -> str:
        lines = [
            self._header,
            f"Gasto registrado: {output.amount} Bs | {output.category} | "
            f"{output.spent_on} | {output.description}",
        ]
        if output.alert:
            lines.append(f"ALERTA: {output.alert}")
        return "\n".join(lines)

    def expenses(self, outputs: list[ExpenseOutput]) -> str:
        lines = [self._header]
        if not outputs:
            lines.append("No hay gastos para ese periodo.")
        for o in outputs:
            lines.append(
                f"{o.spent_on} | {o.category:<12} | {o.amount:>8} Bs | {o.description}"
            )
        return "\n".join(lines)

    def summary(self, output: MonthlySummaryOutput) -> str:
        lines = [self._header, f"Resumen {output.year}-{output.month:02d}"]
        for c in output.categories:
            budget = "-" if c.budget is None else str(c.budget)
            remaining = "-" if c.remaining is None else str(c.remaining)
            lines.append(
                f"{c.category:<12} gastado={c.spent:>8} presupuesto={budget:>8} "
                f"restante={remaining:>8} [{c.status}]"
            )
        return "\n".join(lines)

    def error(self, message: str) -> str:
        return f"{self._header}\nERROR: {message}"


class JsonPresenter(Presenter):
    def __init__(self, author: str) -> None:
        self._author = author

    def _dump(self, kind: str, data: object) -> str:
        payload = {"author": self._author, "type": kind, "data": data}
        return json.dumps(payload, ensure_ascii=False, indent=2, default=str)

    def budget(self, output: BudgetOutput) -> str:
        return self._dump("budget", asdict(output))

    def expense(self, output: ExpenseOutput) -> str:
        return self._dump("expense", asdict(output))

    def expenses(self, outputs: list[ExpenseOutput]) -> str:
        return self._dump("expenses", [asdict(o) for o in outputs])

    def summary(self, output: MonthlySummaryOutput) -> str:
        return self._dump("summary", asdict(output))

    def error(self, message: str) -> str:
        return self._dump("error", {"message": message})
