from code_coverage_monitor.coverage import Coverage


class CoverageProcessor:
    def __init__(self, coverage_data):
        self.coverage = Coverage(coverage_data)

    def process(self):
        coverage_percentage = self.coverage.calculate_coverage()
        return {
            'coverage_percentage': coverage_percentage,
            'coverage_data': self.coverage.get_coverage_data()
        }