from code_coverage_monitor.coverage import Coverage

class CoverageProcessor:
    def __init__(self, coverage_data: dict):
        self.coverage = Coverage(coverage_data)

    def process(self) -> float:
        return self.coverage.calculate_total_coverage()