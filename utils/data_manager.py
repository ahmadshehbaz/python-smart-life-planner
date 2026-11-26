import json
from pathlib import Path
from typing import Any, Dict, List
from models.destination import Destination
from utils.validators import Validators


DEFAULT_DEVELOPER_INFO = {
    "developer_name": "Developer Name Not Configured",
    "github_username": "unconfigured-user",
    "email": "developer@example.com",
}


class DataManager:
    """Handles all JSON persistence safely with corruption recovery."""

    def __init__(self, base_dir: str | Path = ".") -> None:
        self.base_dir = Path(base_dir)
        self.data_dir = self.base_dir / "data"
        self.config_dir = self.base_dir / "config"
        self.reports_dir = self.base_dir / "reports"

        self.destinations_file = self.data_dir / "destinations.json"
        self.trips_file = self.data_dir / "trips.json"
        self.budgets_file = self.data_dir / "budgets.json"
        self.reports_index_file = self.data_dir / "reports_index.json"
        self.developer_file = self.config_dir / "developer.json"

        self._ensure_directories()

    def _ensure_directories(self) -> None:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def read_json(self, path: Path, default: Any) -> Any:
        if not path.exists():
            return default
        try:
            raw = path.read_text(encoding="utf-8").strip()
            if not raw:
                return default
            return json.loads(raw)
        except (json.JSONDecodeError, OSError):
            return default

    def write_json(self, path: Path, payload: Any) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        tmp_path.replace(path)

    def load_destinations(self) -> tuple[List[Destination], str]:
        data = self.read_json(self.destinations_file, {"disclaimer": "", "destinations": []})
        if not isinstance(data, dict):
            return [], "Cost disclaimer unavailable."
        disclaimer = str(
            data.get(
                "disclaimer",
                "All listed costs are estimated averages in PKR and not guaranteed market prices.",
            )
        )
        destinations: List[Destination] = []
        for item in data.get("destinations", []):
            try:
                destinations.append(Destination.from_dict(item))
            except (ValueError, KeyError, TypeError):
                continue
        return destinations, disclaimer

    def load_trips(self) -> List[Dict[str, Any]]:
        data = self.read_json(self.trips_file, [])
        return data if isinstance(data, list) else []

    def save_trips(self, trips: List[Dict[str, Any]]) -> None:
        self.write_json(self.trips_file, trips)

    def load_budgets(self) -> List[Dict[str, Any]]:
        data = self.read_json(self.budgets_file, [])
        return data if isinstance(data, list) else []

    def save_budgets(self, budgets: List[Dict[str, Any]]) -> None:
        self.write_json(self.budgets_file, budgets)

    def load_report_records(self) -> List[Dict[str, Any]]:
        data = self.read_json(self.reports_index_file, [])
        return data if isinstance(data, list) else []

    def append_report_record(self, record: Dict[str, Any]) -> None:
        records = self.load_report_records()
        records.append(record)
        self.write_json(self.reports_index_file, records)

    def load_developer_info(self) -> Dict[str, str]:
        raw = self.read_json(self.developer_file, {})
        if not isinstance(raw, dict):
            return dict(DEFAULT_DEVELOPER_INFO)
        dev_name = str(raw.get("developer_name", "")).strip() or DEFAULT_DEVELOPER_INFO["developer_name"]
        github_user = str(raw.get("github_username", "")).strip() or DEFAULT_DEVELOPER_INFO["github_username"]
        email = str(raw.get("email", "")).strip()
        if not Validators.validate_email(email):
            email = DEFAULT_DEVELOPER_INFO["email"]
        return {
            "developer_name": dev_name,
            "github_username": github_user,
            "email": email,
        }