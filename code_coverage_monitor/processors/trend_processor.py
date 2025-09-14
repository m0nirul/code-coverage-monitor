from typing import List, Dict

class TrendProcessor:
    def __init__(self, data: Dict[str, List[float]]):
        self.data = data

    def calculate_trends(self) -> Dict[str, float]:
        trends = {}
        for key, values in self.data.items():
            if len(values) > 1:
                trends[key] = (values[-1] - values[0]) / (len(values) - 1)
            else:
                trends[key] = 0.0
        return trends
