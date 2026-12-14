"""Перевірка та нормалізація даних форми транзакції."""
import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from finance.models import Transaction

KINDS = ("income", "expense")
MAX_AMOUNT = Decimal("1000000000")
KOPIYKA = Decimal("0.01")
MAX_CATEGORY_LENGTH = 30
MAX_NOTE_LENGTH = 200
DATE_FORMAT = "%Y-%m-%d"


class ValidationError(ValueError):
    pass


def parse_kind(raw):
    if raw not in KINDS:
        raise ValidationError("Тип має бути income або expense")
    return raw


def parse_amount(raw):
    if not raw:
        raise ValidationError("Вкажіть суму")
    try:
        number = Decimal(raw.strip().replace(",", "."))
    except InvalidOperation:
        raise ValidationError("Сума має бути числом") from None
    if not number.is_finite():
        raise ValidationError("Сума має бути числом")
    if number > MAX_AMOUNT:
        raise ValidationError("Сума завелика")
    number = number.quantize(KOPIYKA, rounding=ROUND_HALF_UP)
    if number <= 0:
        raise ValidationError("Сума має бути більшою за нуль")
    return float(number)


def parse_category(raw):
    category = raw.strip()
    if not category:
        raise ValidationError("Вкажіть категорію")
    if len(category) > MAX_CATEGORY_LENGTH:
        raise ValidationError("Назва категорії задовга")
    return category


def parse_date(raw):
    if not raw:
        return datetime.date.today().isoformat()
    try:
        datetime.datetime.strptime(raw, DATE_FORMAT)
    except ValueError:
        raise ValidationError("Дата має бути у форматі РРРР-ММ-ДД") from None
    return raw


def parse_note(raw):
    note = raw.strip()
    if len(note) > MAX_NOTE_LENGTH:
        raise ValidationError("Примітка задовга")
    return note


FIELDS = {
    "kind": parse_kind,
    "amount": parse_amount,
    "category": parse_category,
    "date": parse_date,
    "note": parse_note,
}


def parse_transaction(data):
    """Повертає (транзакція, []) або (None, список помилок)."""
    values, errors = {}, []
    for name, parse in FIELDS.items():
        try:
            values[name] = parse(data.get(name, ""))
        except ValidationError as error:
            errors.append(str(error))
    if errors:
        return None, errors
    return Transaction(**values), []
