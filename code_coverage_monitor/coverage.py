from .validators import DataValidator


class Coverage:
    def __init__(self, data: dict):
        if not DataValidator.validate_coverage_data(data):
            raise ValueError("Invalid coverage data")
        self.data = data

    def get_coverage(self) -> float:
        return self.data['coverage']

    def get_timestamp(self) -> int:
        return self.data['timestamp']