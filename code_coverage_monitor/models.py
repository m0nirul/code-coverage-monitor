from dataclasses import dataclass
from typing import Dict

@dataclass
class CoverageData:
    total_lines: int
    covered_lines: int
    def __init__(self, **kwargs: Dict):
        self.total_lines = kwargs.get('total_lines', 0)
        self.covered_lines = kwargs.get('covered_lines', 0)