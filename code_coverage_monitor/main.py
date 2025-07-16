from code_coverage_monitor.coverage import CoverageData


def main():
    coverage_data = CoverageData(data={})
    data = coverage_data.fetch_coverage_data()
    print(data)

if __name__ == '__main__':
    main()