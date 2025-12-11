from datetime import datetime


def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_coverage(coverage: float) -> bool:
    return 0.0 <= coverage <= 100.0