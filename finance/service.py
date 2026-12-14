import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from finance.models import Transaction


class TransactionService:
    def __init__(self, repository):
        self.repository = repository

    def add_transaction(self, data):
        errors = []
        if data.get("kind") == "income" or data.get("kind") == "expense":
            kind = data.get("kind")
        else:
            errors.append("Тип має бути income або expense")
            kind = None
        amount = None
        if data.get("amount"):
            try:
                number = Decimal(data.get("amount").strip().replace(",", "."))
                if not number.is_finite():
                    errors.append("Сума має бути числом")
                elif number > 1000000000:
                    errors.append("Сума завелика")
                else:
                    number = number.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                    if number <= 0:
                        errors.append("Сума має бути більшою за нуль")
                    amount = float(number)
            except InvalidOperation:
                errors.append("Сума має бути числом")
        else:
            errors.append("Вкажіть суму")
        category = data.get("category", "").strip()
        if category == "":
            errors.append("Вкажіть категорію")
        else:
            if len(category) > 30:
                errors.append("Назва категорії задовга")
        date = data.get("date", "")
        if date == "":
            date = datetime.date.today().isoformat()
        else:
            try:
                datetime.datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                errors.append("Дата має бути у форматі РРРР-ММ-ДД")
        note = data.get("note", "").strip()
        if len(note) > 200:
            errors.append("Примітка задовга")
        if errors:
            return None, errors, None
        t = self.repository.add(Transaction(kind, amount, category, date, note))
        warning = None
        if kind == "expense":
            limit = self.repository.get_budget(category)
            if limit is not None:
                spent = self.repository.spent(category, date[0:7])
                if spent > limit:
                    warning = "Ліміт категорії «" + category + "» перевищено на " + str(round(spent - limit, 2)) + " грн"
                else:
                    if spent > limit * 0.8:
                        warning = "Використано понад 80% ліміту категорії «" + category + "»"
        return t, [], warning
