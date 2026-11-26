from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Any
from .expense import Expense


@dataclass
class Budget:
    budget_id: str
    month: str
    budget_type: str
    total_available: float
    planned_categories: Dict[str, float] = field(default_factory=dict)
    expenses: List[Expense] = field(default_factory=list)
    confirmed: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def __post_init__(self) -> None:
        if self.total_available <= 0:
            raise ValueError("Total monthly available budget must be greater than zero.")
        if not self.month or not self.month.strip():
            raise ValueError("Budget month cannot be empty.")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "budget_id": self.budget_id,
            "month": self.month,
            "budget_type": self.budget_type,
            "total_available": self.total_available,
            "planned_categories": dict(self.planned_categories),
            "expenses": [e.to_dict() for e in self.expenses],
            "confirmed": self.confirmed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Budget":
        return cls(
            budget_id=str(data["budget_id"]),
            month=str(data["month"]),
            budget_type=str(data["budget_type"]),
            total_available=float(data["total_available"]),
            planned_categories={k: float(v) for k, v in data.get("planned_categories", {}).items()},
            expenses=[Expense.from_dict(e) for e in data.get("expenses", [])],
            confirmed=bool(data.get("confirmed", False)),
            created_at=data.get("created_at", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        )