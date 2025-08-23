from matplotlib import pyplot as plt


def plot_trend(data):
    """Plot the trend of code coverage over time.

    Args:
        data (list): A list of tuples containing timestamps and coverage percentages.
    """
    timestamps, coverage = zip(*data)
    plt.plot(timestamps, coverage, marker='o')
    plt.title('Code Coverage Trend')
    plt.xlabel('Time')
    plt.ylabel('Coverage (%)')
    plt.grid(True)
    plt.show()