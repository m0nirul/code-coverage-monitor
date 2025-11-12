import re


class CoverageDataValidator:
    def __init__(self):
        self.valid_pattern = re.compile(r'^[0-9]{1,3}\.[0-9]{1,2}%$')

    def is_valid_coverage(self, coverage_data: str) -> bool:
        return bool(self.valid_pattern.match(coverage_data))

    def validate_coverage_data(self, coverage_data: dict) -> bool:
        for key, value in coverage_data.items():
            if not self.is_valid_coverage(value):
                return False
        return True