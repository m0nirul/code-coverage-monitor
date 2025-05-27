from typing import Dict

class CoverageData:
    def __init__(self, data: Dict[str, int]):
        self.data = data

    def parse_coverage_data(self) -> Dict[str, int]:
        # Placeholder for parsing logic
        return self.data

    def get_total_coverage(self) -> int:
        total = sum(self.data.values())
        return total

    def get_average_coverage(self) -> float:
        total = self.get_total_coverage()
        count = len(self.data)
        return total / count if count > 0 else 0.0