from dataclasses import dataclass

@dataclass
class Transaction:
    date: str
    description: str
    amount: float
    balance: float | None = None
