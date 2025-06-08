from typing import Dict, List


class CoverageData:
    def __init__(self, coverage_data: Dict[str, List[int]]):
        self.coverage_data = coverage_data

    def get_coverage_for_file(self, file_name: str) -> List[int]:
        return self.coverage_data.get(file_name, [])

    def add_coverage_data(self, file_name: str, coverage: List[int]):
        self.coverage_data[file_name] = coverage

    def process_coverage_data(self) -> Dict[str, float]:
        processed_data = {}
        for file_name, coverage in self.coverage_data.items():
            total_lines = sum(coverage)
            covered_lines = sum(1 for c in coverage if c > 0)
            if total_lines > 0:
                processed_data[file_name] = covered_lines / total_lines
        return processed_data