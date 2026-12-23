# Construction project controls

A reproducible earned value management (EVM) analysis for a fictional construction project with a budget at completion (BAC) of $1 million.

## What it demonstrates

Translate cumulative planned value (PV), earned value (EV), and actual cost (AC) into actionable indicators:

| Indicator | Formula | Interpretation |
| --- | --- | --- |
| Cost variance (CV) | EV − AC | Negative = cost overrun |
| Schedule variance (SV) | EV − PV | Negative = less budgeted work earned than planned |
| Cost performance index (CPI) | EV / AC | Below 1 = cost inefficiency |
| Schedule performance index (SPI) | EV / PV | Below 1 = behind plan in earned-value terms |
| Estimate at completion (EAC) | BAC / CPI | Forecast if cumulative cost efficiency persists |
| Variance at completion (VAC) | BAC − EAC | Negative = forecast overrun |

Zero denominators return N/A. The script validates nondecreasing cumulative amounts and PV/EV against BAC.

## Run

Python 3.10+; no external dependencies.

```sh
python model.py
python model.py --input sample.csv --bac 1000000 --output metrics.csv
python -m unittest -v
```

The output CSV can be imported into Excel or Power BI to plot cumulative PV, EV and AC, track CPI/SPI by month and display the forecast EAC.

## Example results

At month six the fictional project has earned $850,000 against $900,000 planned and $930,000 actual cost. CPI = 0.914, SPI = 0.944, CV = −$80,000, SV = −$50,000, and forecast EAC ≈ $1.094M (about $94,118 over budget).

## Limitations

All project data are synthetic: no client or employer information is included. SPI and SV are value-based indicators, not a critical-path schedule or a direct delay forecast. EAC assumes cost efficiency persists; it is not a full bottom-up estimate. A real project would reconcile scope changes, accounting timing, approved baselines and schedule forecasts.
