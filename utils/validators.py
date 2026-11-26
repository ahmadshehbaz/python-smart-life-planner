import re
from datetime import datetime
from typing import Sequence, Optional


class ValidationError(ValueError):
    """Raised when user or file input fails domain validation."""


class Validators:
    MAX_TRAVELLERS = 50
    MAX_DAYS = 30
    VALID_CATEGORIES = ("Budget", "Standard", "Premium")
    VALID_DESTINATION_TYPES = ("Mountains", "Historical Places", "Lakes & Nature", "Any")
    VALID_TRANSPORT = ("Bus", "Train", "Shared Van", "Private Car", "4x4 Jeep", "Air + Jeep")
    VALID_ACCOMMODATION = ("Guest House", "Standard Hotel", "Resort")

    @staticmethod
    def validate_positive_float(value: object, field_name: str = "Amount") -> float:
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValidationError(f"{field_name} cannot be empty.")
        try:
            num = float(value)
        except (TypeError, ValueError) as exc:
            raise ValidationError(f"{field_name} must be a valid number.") from exc
        if num <= 0 or num != num or num == float("inf"):
            raise ValidationError(f"{field_name} must be greater than zero.")
        return round(num, 2)

    @staticmethod
    def validate_non_negative_float(value: object, field_name: str = "Amount") -> float:
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValidationError(f"{field_name} cannot be empty.")
        try:
            num = float(value)
        except (TypeError, ValueError) as exc:
            raise ValidationError(f"{field_name} must be a valid number.") from exc
        if num < 0 or num != num or num == float("inf"):
            raise ValidationError(f"{field_name} cannot be negative.")
        return round(num, 2)

    @classmethod
    def validate_travellers(cls, value: object) -> int:
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValidationError("Number of travellers cannot be empty.")
        if isinstance(value, bool):
            raise ValidationError("Number of travellers must be a whole number.")
        try:
            if isinstance(value, str) and "." in value:
                raise ValidationError("Number of travellers must be a whole number.")
            num = int(value)
        except (TypeError, ValueError) as exc:
            raise ValidationError("Number of travellers must be a whole number.") from exc
        if num < 1:
            raise ValidationError("At least 1 traveller is required.")
        if num > cls.MAX_TRAVELLERS:
            raise ValidationError(f"Maximum supported travellers is {cls.MAX_TRAVELLERS}.")
        return num

    @classmethod
    def validate_days_and_nights(cls, days_val: object, nights_val: object) -> tuple[int, int]:
        try:
            if isinstance(days_val, bool) or (isinstance(days_val, str) and "." in days_val):
                raise ValidationError("Days must be a whole number.")
            days = int(days_val)
        except (TypeError, ValueError) as exc:
            raise ValidationError("Days must be a valid whole number.") from exc

        try:
            if isinstance(nights_val, bool) or (isinstance(nights_val, str) and "." in nights_val):
                raise ValidationError("Nights must be a whole number.")
            nights = int(nights_val)
        except (TypeError, ValueError) as exc:
            raise ValidationError("Nights must be a valid whole number.") from exc

        if days < 1:
            raise ValidationError("Trip duration must be at least 1 day.")
        if days > cls.MAX_DAYS:
            raise ValidationError(f"Maximum supported trip duration is {cls.MAX_DAYS} days.")
        if nights < 0:
            raise ValidationError("Number of nights cannot be negative.")
        if nights > days:
            raise ValidationError("Number of nights cannot exceed number of days.")
        return days, nights

    @staticmethod
    def validate_choice(value: str, allowed: Sequence[str], field_name: str) -> str:
        if not value or not str(value).strip():
            raise ValidationError(f"{field_name} cannot be empty.")
        cleaned = str(value).strip().lower()
        for option in allowed:
            if option.lower() == cleaned:
                return option
        raise ValidationError(f"Invalid {field_name}: '{value}'. Allowed: {', '.join(allowed)}.")

    @staticmethod
    def validate_non_empty_text(value: str, field_name: str, max_len: int = 60) -> str:
        if not value or not str(value).strip():
            raise ValidationError(f"{field_name} cannot be empty.")
        cleaned = str(value).strip()
        if len(cleaned) > max_len:
            raise ValidationError(f"{field_name} must be at most {max_len} characters.")
        return cleaned

    @staticmethod
    def validate_date(date_str: Optional[str]) -> str:
        if not date_str or not date_str.strip():
            return datetime.now().strftime("%Y-%m-%d")
        cleaned = date_str.strip()
        try:
            datetime.strptime(cleaned, "%Y-%m-%d")
            return cleaned
        except ValueError as exc:
            raise ValidationError("Date must follow YYYY-MM-DD format.") from exc

    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
        return bool(re.match(pattern, email.strip()))