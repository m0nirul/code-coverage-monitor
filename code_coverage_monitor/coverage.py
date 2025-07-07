from typing import Dict

class Coverage:
    def __init__(self, coverage_data: Dict[str, float]):
        self.coverage_data = coverage_data

    def calculate_total_coverage(self) -> float:
        total_lines = sum(self.coverage_data.values())
        covered_lines = sum(value for value in self.coverage_data.values() if value > 0)
        return (covered_lines / total_lines) * 100 if total_lines > 0 else 0

    def get_coverage_per_file(self) -> Dict[str, float]:
        return self.coverage_data