# Executive Reporting

## Weekly portfolio brief
1. Executive summary.
2. Biblr: objective, milestone, progress evidence, blockers, next actions.
3. PIA: objective, milestone, progress evidence, blockers, next actions.
4. ICS: objective, commercial validation, pipeline, revenue evidence, blockers.
5. Cross-venture dependencies and reusable opportunities.
6. Time and cost consumption versus approved commitments.
7. Risks, failed tests and stale reports.
8. Decisions required from Founder.
9. Recommendations ranked by impact, urgency and confidence.

## Evidence discipline
Label each statement:
- VERIFIED: supported by accessible evidence.
- REPORTED: stated by a supervisor but not independently checked.
- INFERRED: derived from available data.
- PROPOSED: recommendation, not an approved decision.
- UNKNOWN: evidence unavailable or stale.

Never present targets as achieved results or forecasts as actual revenue.

## Business indicators

Source: one private CSV, outside every repository, read by `scripts/business_results.py`. Results are per project and offer. Real figures never enter this public repository.

| Indicator | Rule |
|---|---|
| Revenue | `recebimento` minus `devolucao`. Clicks, pending orders, estimates and promises are not revenue |
| Costs | `despesa` |
| Margin | (revenue - costs) / revenue. Before taxes unless they are recorded as costs |
| Human hours | Sum of `horas`, sales included. `sem_horas` counts events without hours |
| Result per hour | (revenue - costs) / hours |
| Quality | Average customer or Founder score, 1 to 5 |
| Automation | Automated steps / total steps of the deliveries |
| Return | (revenue - costs) / (costs + hours x hour rate). Unknown without the Founder's hour rate |
| Recurrence | Customers with more than one payment |

Missing data is reported as unknown, never as zero. A correction edits the original row; the script refuses a repeated event. Affiliate commissions enter only when paid, using the program as the customer code. ICS keeps the detailed reconciliation.

```
python scripts/business_results.py --init C:\privado\resultados.csv
python scripts/business_results.py C:\privado\resultados.csv --max-hours 25 --max-days 30
```

Weekly routine: record the week's events, run the script, run the governance `--activity` check and write one decision.
