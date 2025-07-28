from datetime import datetime

class CoverageProcessor:
    def __init__(self, coverage_data):
        self.coverage_data = coverage_data

    def process(self):
        # Placeholder for processing logic
        processed_data = []
        for data in self.coverage_data:
            processed_data.append({
                'timestamp': data['timestamp'],
                'coverage': self.calculate_coverage(data['lines_covered'], data['total_lines'])
            })
        return processed_data

    def calculate_coverage(self, lines_covered, total_lines):
        if total_lines == 0:
            return 0.0
        return (lines_covered / total_lines) * 100
