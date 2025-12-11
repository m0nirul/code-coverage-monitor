import matplotlib.pyplot as plt

from code_coverage_monitor.models import CoverageData


def plot_trend(data: list[CoverageData]) -> None:
    dates = [entry.date for entry in data]
    coverages = [entry.coverage for entry in data]
    plt.plot(dates, coverages, marker='o')
    plt.title('Code Coverage Trend')
    plt.xlabel('Date')
    plt.ylabel('Coverage Percentage')
    plt.grid(True)
    plt.show()