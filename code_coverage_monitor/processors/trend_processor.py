from typing import List


class TrendProcessor:
    def __init__(self):
        pass
    
    def calculate_trend(self, coverage_data: List[float]) -> float:
        """Calculate the trend of coverage data.
        
        Args:
            coverage_data (List[float]): List of coverage percentages.
        
        Returns:
            float: Trend value.
        """
        if not coverage_data:
            raise ValueError("Coverage data list cannot be empty")
        
        # Calculate the slope of the trend line
        n = len(coverage_data)
        sum_x = sum(range(n))
        sum_y = sum(coverage_data)
        sum_xy = sum(x * y for x, y in enumerate(coverage_data))
        sum_x_squared = sum(x ** 2 for x in range(n))
        
        if sum_x_squared == sum_x ** 2 / n:
            raise ValueError("All coverage data points are the same, cannot calculate trend")
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x_squared - sum_x ** 2)
        return slope
    