from code_coverage_monitor.coverage import CoverageData


class CoverageProcessor:
    def __init__(self, coverage_data: CoverageData):
        self.coverage_data = coverage_data

    def process(self) -> Dict[str, float]:
        return self.coverage_data.process_coverage_data()