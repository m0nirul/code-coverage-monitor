from typing import Dict, List

class CoverageProcessor:
    def __init__(self, data: Dict[str, List[int]]):
        self.data = data

    def process(self) -> Dict[str, float]:
        processed_data = {}
        for key, values in self.data.items():
            if values:
                processed_data[key] = sum(values) / len(values)
            else:
                processed_data[key] = 0.0
        return processed_data
