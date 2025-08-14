from typing import List

import numpy as np

class TrendProcessor:
    def __init__(self, coverage_data: List[float]):
        self.coverage_data = coverage_data

    def calculate_trend(self) -> float:
        if len(self.coverage_data) < 2:
            raise ValueError('Not enough data points to calculate trend')
        trend = np.polyfit(range(len(self.coverage_data)), self.coverage_data, 1)[0]
        return trend

    def get_trend_label(self) -> str:
        trend = self.calculate_trend()
        if trend > 0.01:
            return 'Increasing'
        elif trend < -0.01:
            return 'Decreasing'
        else:
            return 'Stable'