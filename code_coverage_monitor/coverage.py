from typing import List


class Coverage:
    def __init__(self, data: List[dict]):
        self.data = data
    
    def get_coverage_data(self) -> List[dict]:
        return self.data
    
    def add_coverage_record(self, record: dict):
        self.data.append(record)
