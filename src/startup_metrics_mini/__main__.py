import argparse

from .io import load_metrics
from .metrics import summarize


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path")
    args = parser.parse_args()

    print("month,nrr,gross_margin,burn_multiple,runway,revenue_growth")
    for row in summarize(load_metrics(args.csv_path)):
        print(
            f"{row['month']},"
            f"{row['nrr']:.3f},"
            f"{row['gross_margin']:.3f},"
            f"{row['burn_multiple']:.2f},"
            f"{row['runway']:.1f},"
            f"{row['revenue_growth']:.3f}"
        )


if __name__ == "__main__":
    main()
