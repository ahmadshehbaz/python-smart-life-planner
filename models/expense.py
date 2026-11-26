from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass
class Expense:
    expense_id: str
    category: str
    amount: float
    description: str
    date: str

    def __post_init__(self) -> None:
        if not self.expense_id or not self.expense_id.strip():
            raise ValueError("Expense ID cannot be empty.")
        if not self.category or not self.category.strip():
            raise ValueError("Expense category cannot be empty.")
        if self.amount <= 0:
            raise ValueError("Expense amount must be greater than zero.")
        self.category = self.category.strip()
        self.description = (self.description or "General expense").strip()

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Expense":
        return cls(
            expense_id=str(data["expense_id"]),
            category=str(data["category"]),
            amount=float(data["amount"]),
            description=str(data.get("description", "")),
            date=str(data.get("date", "")),
        )