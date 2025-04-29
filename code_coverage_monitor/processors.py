from typing import List
from models import CoverageData

class CoverageProcessor:
    def __init__(self, data: List[CoverageData]):
        self.data = data

    def calculate_average_coverage(self) -> float:
        if not self.data:
            return 0.0
        total_coverage = sum(item.coverage for item in self.data)
        return total_coverage / len(self.data)

    def get_coverage_trend(self) -> List[float]:
        return [item.coverage for item in self.data]
