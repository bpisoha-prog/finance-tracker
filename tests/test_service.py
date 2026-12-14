import pytest

from finance.repository import Repository
from finance.service import TransactionService, budget_message


@pytest.fixture
def service():
    return TransactionService(Repository(":memory:"))


def expense(amount, category="Їжа", date="2026-12-14"):
    return {"kind": "expense", "amount": amount, "category": category, "date": date}


def test_should_save_transaction_when_data_is_valid(service):
    # Act
    service.add_transaction(expense("100"))
    # Assert
    assert [t.amount for t in service.history()] == [100.0]


def test_should_not_save_transaction_when_data_is_invalid(service):
    # Act
    service.add_transaction(expense("-1"))
    # Assert
    assert service.history() == []


def test_should_warn_when_budget_is_exceeded(service):
    # Arrange
    service.repository.set_budget("Їжа", 100)
    # Act
    _, _, warning = service.add_transaction(expense("150"))
    # Assert
    assert "перевищено на 50" in warning


def test_should_ignore_other_months_when_checking_budget(service):
    # Arrange
    service.repository.set_budget("Їжа", 100)
    service.add_transaction(expense("90", date="2026-11-30"))
    # Act
    _, _, warning = service.add_transaction(expense("50"))
    # Assert
    assert warning is None


@pytest.mark.parametrize("spent, expected", [(80, False), (80.01, True), (100, True)])
def test_should_warn_only_when_spent_is_above_threshold(spent, expected):
    # Act
    result = budget_message("Їжа", spent, 100)
    # Assert
    assert (result is not None) is expected


def test_should_not_warn_when_income_exceeds_category_limit(service):
    # Arrange
    service.repository.set_budget("Їжа", 100)
    # Act
    _, _, warning = service.add_transaction({"kind": "income", "amount": "500", "category": "Їжа"})
    # Assert
    assert warning is None


def test_should_list_newest_first_when_history_is_requested(service):
    # Arrange
    service.add_transaction(expense("1", date="2026-12-10"))
    service.add_transaction(expense("2", date="2026-12-14"))
    service.add_transaction(expense("3", date="2026-12-12"))
    # Act
    dates = [t.date for t in service.history()]
    # Assert
    assert dates == ["2026-12-14", "2026-12-12", "2026-12-10"]
