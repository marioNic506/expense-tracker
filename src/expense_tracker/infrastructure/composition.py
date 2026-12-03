import os
from dataclasses import dataclass

from expense_tracker.adapters.controller import ExpenseController
from expense_tracker.adapters.in_memory_repository import InMemoryExpenseRepository
from expense_tracker.adapters.presenters import JsonPresenter, Presenter, TextPresenter
from expense_tracker.application.ports import ExpenseRepository
from expense_tracker.application.use_cases import (
    DefineBudget,
    ListExpenses,
    MonthlySummary,
    RegisterExpense,
)
from expense_tracker.infrastructure.sqlite_repository import SqliteExpenseRepository


@dataclass(frozen=True)
class Settings:
    storage: str = "sqlite"
    db_path: str = "expenses.db"
    output_format: str = "text"
    author: str = "Mario Javier Vargas"

    @classmethod
    def from_env(cls) -> "Settings":
        defaults = cls()
        return cls(
            storage=os.getenv("EXPENSE_STORAGE", defaults.storage),
            db_path=os.getenv("EXPENSE_DB_PATH", defaults.db_path),
            output_format=os.getenv("EXPENSE_FORMAT", defaults.output_format),
            author=os.getenv("EXPENSE_AUTHOR", defaults.author),
        )


def build_controller(settings: Settings) -> ExpenseController:
    repository: ExpenseRepository
    if settings.storage == "sqlite":
        repository = SqliteExpenseRepository(settings.db_path)
    elif settings.storage == "memory":
        repository = InMemoryExpenseRepository()
    else:
        raise ValueError(f"Unknown storage: {settings.storage}")

    if settings.output_format == "json":
        presenter: Presenter = JsonPresenter(settings.author)
    elif settings.output_format == "text":
        presenter = TextPresenter(settings.author)
    else:
        raise ValueError(f"Unknown output format: {settings.output_format}")
    return ExpenseController(
        DefineBudget(repository),
        RegisterExpense(repository),
        ListExpenses(repository),
        MonthlySummary(repository),
        presenter,
    )
