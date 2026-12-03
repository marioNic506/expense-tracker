class DomainError(Exception):
    """Base class for business rule violations."""


class InvalidAmountError(DomainError):
    pass


class InvalidCategoryError(DomainError):
    pass


class FutureDateError(DomainError):
    pass


class InvalidBudgetError(DomainError):
    pass
