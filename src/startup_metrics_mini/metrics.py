from dataclasses import dataclass
from typing import Any


@dataclass
class MonthMetrics:
    month: str
    starting_mrr: float
    new_mrr: float
    expansion_mrr: float
    contraction_mrr: float
    churned_mrr: float
    revenue: float
    cogs: float
    cash: float
    burn: float


def nrr(row: MonthMetrics) -> float:
    if row.starting_mrr == 0:
        return 0.0
    retained = row.starting_mrr + row.expansion_mrr - row.contraction_mrr - row.churned_mrr
    return retained / row.starting_mrr


def gross_margin(row: MonthMetrics) -> float:
    if row.revenue == 0:
        return 0.0
    return (row.revenue - row.cogs) / row.revenue


def burn_multiple(row: MonthMetrics) -> float:
    net_new_arr = (row.new_mrr + row.expansion_mrr - row.contraction_mrr - row.churned_mrr) * 12
    if net_new_arr <= 0:
        return 0.0
    return row.burn / net_new_arr


def runway(row: MonthMetrics) -> float:
    if row.burn <= 0:
        return 0.0
    return row.cash / row.burn


def summarize(rows: list[MonthMetrics]) -> list[dict[str, Any]]:
    output = []
    last_revenue = None
    for row in rows:
        growth = 0.0
        if last_revenue:
            growth = (row.revenue - last_revenue) / last_revenue
        last_revenue = row.revenue

        output.append({
            "month": row.month,
            "nrr": nrr(row),
            "gross_margin": gross_margin(row),
            "burn_multiple": burn_multiple(row),
            "runway": runway(row),
            "revenue_growth": growth,
        })
    return output
