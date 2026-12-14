from dataclasses import dataclass


@dataclass
class Transaction:
    kind: str
    amount: float
    category: str
    date: str
    note: str = ""
    id: int | None = None
