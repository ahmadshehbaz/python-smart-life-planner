from collections import namedtuple
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List, Dict, Any, Optional
import copy

# Namedtuple for structured cost breakdown reporting
CostBreakdown = namedtuple(
    "CostBreakdown",
    [
        "transportation",
        "required_rooms",
        "accommodation",
        "food",
        "activities",
        "miscellaneous",
        "subtotal",
        "emergency_allowance",
        "total_cost",
        "cost_per_person",
    ],
)


@dataclass
class TripPlan:
    trip_id: str
    departure_city: str
    destination_name: str
    destination_type: str
    available_budget: float
    travellers: int
    days: int
    nights: int
    travel_category: str = "Standard"
    transport_pref: str = "Bus"
    accommodation_pref: str = "Standard Hotel"
    emergency_pct: float = 0.10
    confirmed: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    breakdown: Optional[Dict[str, Any]] = None
    feasibility_status: str = "Pending"
    budget_difference: float = 0.0
    itinerary: List[Dict[str, Any]] = field(default_factory=list)

    def clone(self) -> "TripPlan":
        return copy.deepcopy(self)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TripPlan":
        return cls(
            trip_id=data["trip_id"],
            departure_city=data["departure_city"],
            destination_name=data["destination_name"],
            destination_type=data.get("destination_type", "Any"),
            available_budget=float(data["available_budget"]),
            travellers=int(data["travellers"]),
            days=int(data["days"]),
            nights=int(data["nights"]),
            travel_category=data.get("travel_category", "Standard"),
            transport_pref=data.get("transport_pref", "Bus"),
            accommodation_pref=data.get("accommodation_pref", "Standard Hotel"),
            emergency_pct=float(data.get("emergency_pct", 0.10)),
            confirmed=bool(data.get("confirmed", False)),
            created_at=data.get("created_at", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            breakdown=data.get("breakdown"),
            feasibility_status=data.get("feasibility_status", "Pending"),
            budget_difference=float(data.get("budget_difference", 0.0)),
            itinerary=list(data.get("itinerary", [])),
        )