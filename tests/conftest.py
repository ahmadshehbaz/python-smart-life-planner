import json
import pytest
from utils.data_manager import DataManager
from services.trip_planner import TripPlanner
from services.budget_manager import MonthlyBudgetManager
from pdf.pdf_generator import PDFReportGenerator


SAMPLE_DESTINATIONS = {
    "disclaimer": "Estimated costs only.",
    "destinations": [
        {
            "name": "Murree",
            "region": "Punjab",
            "category": "Mountains",
            "transport_cost_per_person": 3000,
            "accommodation_per_room_night": 6000,
            "food_per_person_day": 2000,
            "activities_per_person_day": 1000,
            "misc_fixed": 1000,
            "room_capacity": 3,
            "supported_categories": ["Budget", "Standard", "Premium"],
            "supported_transport": ["Bus", "Shared Van", "Private Car"],
            "supported_accommodation": ["Guest House", "Standard Hotel", "Resort"],
            "highlights": ["Mall Road", "Patriata"],
        },
        {
            "name": "Hunza",
            "region": "Gilgit-Baltistan",
            "category": "Mountains",
            "transport_cost_per_person": 15000,
            "accommodation_per_room_night": 12000,
            "food_per_person_day": 3000,
            "activities_per_person_day": 2500,
            "misc_fixed": 4000,
            "room_capacity": 2,
            "supported_categories": ["Standard", "Premium"],
            "supported_transport": ["Shared Van", "Private Car"],
            "supported_accommodation": ["Standard Hotel", "Resort"],
            "highlights": ["Baltit Fort", "Attabad Lake"],
        },
        {
            "name": "Lahore",
            "region": "Punjab",
            "category": "Historical Places",
            "transport_cost_per_person": 2500,
            "accommodation_per_room_night": 5000,
            "food_per_person_day": 1800,
            "activities_per_person_day": 1000,
            "misc_fixed": 1000,
            "room_capacity": 2,
            "supported_categories": ["Budget", "Standard", "Premium"],
            "supported_transport": ["Bus", "Train", "Private Car"],
            "supported_accommodation": ["Guest House", "Standard Hotel", "Resort"],
            "highlights": ["Badshahi Mosque", "Lahore Fort"],
        },
    ],
}


@pytest.fixture
def temp_env(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "config").mkdir()
    (tmp_path / "data" / "destinations.json").write_text(
        json.dumps(SAMPLE_DESTINATIONS), encoding="utf-8"
    )
    (tmp_path / "config" / "developer.json").write_text(
        json.dumps(
            {
                "developer_name": "Test Student",
                "github_username": "test-student-dev",
                "email": "student@university.edu.pk",
            }
        ),
        encoding="utf-8",
    )
    dm = DataManager(tmp_path)
    return {
        "root": tmp_path,
        "dm": dm,
        "planner": TripPlanner(dm),
        "budget_mgr": MonthlyBudgetManager(dm),
        "pdf_gen": PDFReportGenerator(dm),
    }