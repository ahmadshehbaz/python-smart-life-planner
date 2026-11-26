from utils.data_manager import DataManager


def test_corrupted_and_missing_json_handled_safely(tmp_path):
    dm = DataManager(tmp_path)
    assert dm.load_trips() == []
    assert dm.load_budgets() == []

    # Corrupt JSON files
    dm.trips_file.write_text("{corrupted json!!!", encoding="utf-8")
    dm.developer_file.write_text("not valid json", encoding="utf-8")

    assert dm.load_trips() == []
    dev = dm.load_developer_info()
    assert "developer_name" in dev
    assert "@" in dev["email"]