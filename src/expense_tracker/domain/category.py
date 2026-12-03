from enum import Enum

from expense_tracker.domain.errors import InvalidCategoryError


class Category(Enum):
    FOOD = "alimentacion"
    TRANSPORT = "transporte"
    EDUCATION = "educacion"
    LEISURE = "ocio"
    HEALTH = "salud"

    @classmethod
    def parse(cls, text: str) -> "Category":
        normalized = text.strip().lower()
        for category in cls:
            if category.value == normalized:
                return category
        valid = ", ".join(c.value for c in cls)
        raise InvalidCategoryError(
            f"La categoría '{text}' no existe. Categorías válidas: {valid}."
        )
