from typing import List

from code_coverage_monitor.models import CoverageData


def process_trend_data(coverage_data: List[CoverageData]) -> dict:
    """Processes the trend data to prepare it for visualization.

    Args:
        coverage_data (List[CoverageData]): List of coverage data points.

    Returns:
        dict: Processed trend data.
    """
    processed_data = {}
    for data in coverage_data:
        if data.date in processed_data:
            processed_data[data.date].append(data.coverage)
        else:
            processed_data[data.date] = [data.coverage]
    return processed_data


def calculate_trend(processed_data: dict) -> dict:
    """Calculates the trend based on the processed data.

    Args:
        processed_data (dict): Processed coverage data.

    Returns:
        dict: Trend data.
    """
    trend_data = {}
    for date, coverages in processed_data.items():
        average_coverage = sum(coverages) / len(coverages)
        trend_data[date] = average_coverage
    return trend_data