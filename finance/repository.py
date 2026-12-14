import sqlite3

from finance.models import Transaction


class Repository:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS transactions ("
            "id INTEGER PRIMARY KEY, kind TEXT, amount REAL, "
            "category TEXT, date TEXT, note TEXT)"
        )
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS budgets (category TEXT PRIMARY KEY, amount REAL)"
        )

    def add(self, t):
        cur = self.db.execute(
            "INSERT INTO transactions (kind, amount, category, date, note) VALUES (?, ?, ?, ?, ?)",
            (t.kind, t.amount, t.category, t.date, t.note),
        )
        self.db.commit()
        t.id = cur.lastrowid
        return t

    def all(self):
        rows = self.db.execute(
            "SELECT kind, amount, category, date, note, id FROM transactions ORDER BY date DESC, id DESC"
        )
        return [Transaction(*row) for row in rows]

    def set_budget(self, category, amount):
        self.db.execute("INSERT OR REPLACE INTO budgets VALUES (?, ?)", (category, amount))
        self.db.commit()

    def get_budget(self, category):
        row = self.db.execute("SELECT amount FROM budgets WHERE category = ?", (category,)).fetchone()
        return row[0] if row else None

    def spent(self, category, month):
        row = self.db.execute(
            "SELECT SUM(amount) FROM transactions WHERE kind = 'expense' AND category = ? AND date LIKE ?",
            (category, month + "%"),
        ).fetchone()
        return row[0] or 0
