'''
Trend Visualization Module
==========================

This module is responsible for generating visualizations of code coverage trends over time.

Functions:
----------
- `generate_trend_plot(data)`: Generates a plot of the coverage trend data.
- `save_plot(file_path)`: Saves the generated plot to a file.
'''

import matplotlib.pyplot as plt

def generate_trend_plot(data):
    """Generates a plot of the coverage trend data.

    Args:
        data (list): A list of coverage data points.
    """
    plt.figure(figsize=(10, 5))
    plt.plot(data, marker='o')
    plt.title('Code Coverage Trend')
    plt.xlabel('Time')
    plt.ylabel('Coverage (%)')
    plt.grid(True)
    return plt

def save_plot(file_path):
    """Saves the generated plot to a file.

    Args:
        file_path (str): The path to save the plot.
    """
    plt.savefig(file_path)
    plt.close()