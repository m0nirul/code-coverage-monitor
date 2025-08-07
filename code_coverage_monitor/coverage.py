from typing import List
from .models import CoverageData
from .processors.trend_processor import TrendProcessor

class CoverageMonitor:
    def __init__(self):
        self.coverage_data = []

    def add_coverage_data(self, data: CoverageData):
        self.coverage_data.append(data)

    def get_coverage_trend(self) -> List[float]:
        return [data.coverage_percentage for data in self.coverage_data]

    def visualize_trend(self):
        trend_processor = TrendProcessor(self.get_coverage_trend())
        trend_processor.plot_trend()