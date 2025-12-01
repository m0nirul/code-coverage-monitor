from typing import Dict


class Coverage:
    def __init__(self, data: Dict):
        self.data = data

    def calculate_coverage(self) -> float:
        total_lines = sum(self.data.values())
        covered_lines = sum(value for value in self.data.values() if value > 0)
        return (covered_lines / total_lines) * 100 if total_lines > 0 else 0.0

    def get_coverage_data(self) -> Dict:
        return self.data