import json
from decimal import Decimal

from expense_tracker.adapters.presenters import JsonPresenter, TextPresenter
from expense_tracker.application.dto import BudgetOutput


def test_text_presenter_shows_author_name():
    out = TextPresenter("Mario Javier Vargas").budget(
        BudgetOutput("ocio", Decimal("100"))
    )
    assert "Mario Javier Vargas" in out


def test_json_presenter_returns_valid_json():
    out = JsonPresenter("Mario Javier Vargas").budget(
        BudgetOutput("ocio", Decimal("100"))
    )
    assert json.loads(out)["data"]["category"] == "ocio"
