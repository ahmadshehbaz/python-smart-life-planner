import pytest
from utils.validators import Validators, ValidationError


@pytest.mark.parametrize("bad_amount", ["", "   ", "abc", None, 0, -500, float("nan")])
def test_validate_positive_float_rejects_invalid(bad_amount):
    with pytest.raises(ValidationError):
        Validators.validate_positive_float(bad_amount, "Budget")


@pytest.mark.parametrize("bad_travellers", ["", "two", 0, -3, 2.5, "2.5", 51, True])
def test_validate_travellers_rejects_invalid(bad_travellers):
    with pytest.raises(ValidationError):
        Validators.validate_travellers(bad_travellers)


@pytest.mark.parametrize(
    "days,nights",
    [
        (0, 0),
        (-2, 0),
        (3, -1),
        (3, 4),
        (31, 5),
        ("abc", 1),
    ],
)
def test_validate_days_and_nights_invalid_combinations(days, nights):
    with pytest.raises(ValidationError):
        Validators.validate_days_and_nights(days, nights)


def test_validate_days_and_nights_valid_zero_nights():
    assert Validators.validate_days_and_nights(1, 0) == (1, 0)
    assert Validators.validate_days_and_nights(4, 3) == (4, 3)


def test_validate_email():
    assert Validators.validate_email("ali.khan@example.com") is True
    assert Validators.validate_email("invalid-email") is False
    assert Validators.validate_email("") is False