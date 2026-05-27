import csv
from pathlib import Path

from .metrics import MonthMetrics


def load_metrics(path: str) -> list[MonthMetrics]:
    rows = []
    with Path(path).open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            rows.append(MonthMetrics(
                month=row["month"],
                starting_mrr=float(row["starting_mrr"]),
                new_mrr=float(row["new_mrr"]),
                expansion_mrr=float(row["expansion_mrr"]),
                contraction_mrr=float(row["contraction_mrr"]),
                churned_mrr=float(row["churned_mrr"]),
                revenue=float(row["revenue"]),
                cogs=float(row["cogs"]),
                cash=float(row["cash"]),
                burn=float(row["burn"]),
            ))
    return rows
