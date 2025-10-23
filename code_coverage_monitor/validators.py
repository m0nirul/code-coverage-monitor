from typing import Any, Dict


class DataValidator:
    @staticmethod
    def validate_coverage_data(data: Dict[str, Any]) -> bool:
        # Basic validation for coverage data
        if not isinstance(data, dict):
            return False
        if 'timestamp' not in data or 'coverage' not in data:
            return False
        if not isinstance(data['timestamp'], int):
            return False
        if not isinstance(data['coverage'], (int, float)):
            return False
        return True

    @staticmethod
    def validate_trend_data(data: Dict[str, Any]) -> bool:
        # Basic validation for trend data
        if not isinstance(data, dict):
            return False
        if 'start_date' not in data or 'end_date' not in data or 'trends' not in data:
            return False
        if not isinstance(data['start_date'], str) or not isinstance(data['end_date'], str):
            return False
        if not isinstance(data['trends'], list):
            return False
        return True