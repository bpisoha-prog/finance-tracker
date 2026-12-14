import datetime

import pytest

from finance.validation import ValidationError, parse_amount, parse_category, parse_date, parse_note, parse_transaction


def test_should_return_number_when_amount_uses_comma():
    # Arrange
    raw = "125,50"
    # Act
    result = parse_amount(raw)
    # Assert
    assert result == 125.50


def test_should_round_half_up_when_amount_has_three_decimals():
    # Arrange
    raw = "10.005"
    # Act
    result = parse_amount(raw)
    # Assert
    assert result == 10.01


@pytest.mark.parametrize("raw", ["", "abc", "0", "-5", "0.001", "nan", "inf", "1000000000.01"])
def test_should_raise_error_when_amount_is_invalid(raw):
    # Act & Assert
    with pytest.raises(ValidationError):
        parse_amount(raw)


def test_should_accept_category_when_length_is_exactly_30():
    # Arrange
    raw = "a" * 30
    # Act
    result = parse_category(raw)
    # Assert
    assert result == raw


def test_should_raise_error_when_category_is_only_spaces():
    # Act & Assert
    with pytest.raises(ValidationError):
        parse_category("   ")


def test_should_use_today_when_date_is_empty():
    # Act
    result = parse_date("")
    # Assert
    assert result == datetime.date.today().isoformat()


def test_should_collect_all_errors_when_form_is_empty():
    # Arrange
    data = {}
    # Act
    transaction, errors = parse_transaction(data)
    # Assert
    assert transaction is None and len(errors) == 3


def test_should_report_error_when_kind_is_unknown():
    # Arrange
    data = {"kind": "transfer", "amount": "10", "category": "Інше"}
    # Act
    _, errors = parse_transaction(data)
    # Assert
    assert errors == ["Тип має бути income або expense"]


def test_should_raise_error_when_date_does_not_exist():
    # Arrange
    raw = "2026-02-30"
    # Act & Assert
    with pytest.raises(ValidationError):
        parse_date(raw)


def test_should_raise_error_when_note_is_longer_than_200():
    # Arrange
    raw = "a" * 201
    # Act & Assert
    with pytest.raises(ValidationError):
        parse_note(raw)
