from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Destination:
    name: str
    region: str
    category: str
    transport_cost_per_person: float
    accommodation_per_room_night: float
    food_per_person_day: float
    activities_per_person_day: float
    misc_fixed: float
    room_capacity: int
    supported_categories: List[str] = field(default_factory=lambda: ["Budget", "Standard", "Premium"])
    supported_transport: List[str] = field(default_factory=lambda: ["Bus", "Shared Van", "Private Car"])
    supported_accommodation: List[str] = field(default_factory=lambda: ["Guest House", "Standard Hotel", "Resort"])
    highlights: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Destination name cannot be empty.")
        if self.room_capacity < 1:
            raise ValueError(f"Invalid room capacity for {self.name}: {self.room_capacity}")
        for attr in (
            "transport_cost_per_person",
            "accommodation_per_room_night",
            "food_per_person_day",
            "activities_per_person_day",
            "misc_fixed",
        ):
            val = getattr(self, attr)
            if val < 0:
                raise ValueError(f"{attr} cannot be negative for {self.name}.")

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Destination":
        required = {
            "name",
            "region",
            "category",
            "transport_cost_per_person",
            "accommodation_per_room_night",
            "food_per_person_day",
            "activities_per_person_day",
            "misc_fixed",
            "room_capacity",
        }
        missing = required - set(data.keys())
        if missing:
            raise ValueError(f"Missing destination fields: {', '.join(sorted(missing))}")
        return cls(
            name=str(data["name"]).strip(),
            region=str(data["region"]).strip(),
            category=str(data["category"]).strip(),
            transport_cost_per_person=float(data["transport_cost_per_person"]),
            accommodation_per_room_night=float(data["accommodation_per_room_night"]),
            food_per_person_day=float(data["food_per_person_day"]),
            activities_per_person_day=float(data["activities_per_person_day"]),
            misc_fixed=float(data["misc_fixed"]),
            room_capacity=int(data["room_capacity"]),
            supported_categories=list(data.get("supported_categories", ["Budget", "Standard", "Premium"])),
            supported_transport=list(data.get("supported_transport", ["Bus", "Shared Van", "Private Car"])),
            supported_accommodation=list(data.get("supported_accommodation", ["Guest House", "Standard Hotel", "Resort"])),
            highlights=list(data.get("highlights", [])),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "region": self.region,
            "category": self.category,
            "transport_cost_per_person": self.transport_cost_per_person,
            "accommodation_per_room_night": self.accommodation_per_room_night,
            "food_per_person_day": self.food_per_person_day,
            "activities_per_person_day": self.activities_per_person_day,
            "misc_fixed": self.misc_fixed,
            "room_capacity": self.room_capacity,
            "supported_categories": self.supported_categories,
            "supported_transport": self.supported_transport,
            "supported_accommodation": self.supported_accommodation,
            "highlights": self.highlights,
        }