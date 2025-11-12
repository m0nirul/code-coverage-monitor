from .validators import CoverageDataValidator


class Coverage:
    def __init__(self, data: dict):
        self.data = data
        self.validator = CoverageDataValidator()

    def validate(self) -> bool:
        return self.validator.validate_coverage_data(self.data)

    def get_coverage(self) -> dict:
        if not self.validate():
            raise ValueError("Invalid coverage data")
        return self.data