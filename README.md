# Startup Metrics Mini

Small CLI that reads monthly startup metrics and prints basic SaaS health numbers.

It calculates:

- net revenue retention
- gross margin
- burn multiple
- months of runway
- month over month revenue growth

## Run

```bash
python -m startup_metrics_mini data/sample_metrics.csv
```

## Metrics

```text
nrr = (starting_mrr + expansion - contraction - churn) / starting_mrr
gross_margin = (revenue - cogs) / revenue
burn_multiple = net_burn / net_new_arr
runway = cash / monthly_burn
```

The point is to keep the math visible, not to make a big dashboard.
