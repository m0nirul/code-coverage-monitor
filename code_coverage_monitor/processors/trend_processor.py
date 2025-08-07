from typing import List

import matplotlib.pyplot as plt
import numpy as np

class TrendProcessor:
    def __init__(self, data: List[float]):
        self.data = data

    def plot_trend(self, title: str = 'Code Coverage Trend', xlabel: str = 'Time', ylabel: str = 'Coverage %'):
        plt.figure(figsize=(10, 5))
        plt.plot(self.data, marker='o', linestyle='-', color='b')
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True)
        plt.show()