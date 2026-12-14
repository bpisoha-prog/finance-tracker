from finance.validation import parse_transaction


WARNING_THRESHOLD = 0.8


def budget_message(category, spent, limit):
    if spent > limit:
        return f"Ліміт категорії «{category}» перевищено на {round(spent - limit, 2)} грн"
    if spent > limit * WARNING_THRESHOLD:
        return f"Використано понад {WARNING_THRESHOLD:.0%} ліміту категорії «{category}»"
    return None


class TransactionService:
    def __init__(self, repository):
        self.repository = repository

    def add_transaction(self, data):
        """Повертає (транзакція, помилки, попередження про ліміт)."""
        transaction, errors = parse_transaction(data)
        if errors:
            return None, errors, None
        self.repository.add(transaction)
        return transaction, [], self._budget_warning(transaction)

    def history(self):
        return self.repository.all()

    def _budget_warning(self, transaction):
        if transaction.kind != "expense":
            return None
        limit = self.repository.get_budget(transaction.category)
        if limit is None:
            return None
        spent = self.repository.spent(transaction.category, transaction.date[:7])
        return budget_message(transaction.category, spent, limit)
