# Data Dictionary

## cdc_addm_prevalence_trend_2000_2022.csv

- `surveillance_year`: CDC ADDM surveillance year.
- `birth_year`: Birth year corresponding to 8-year-old cohort.
- `number_addm_sites`: Number of ADDM sites reporting that year.
- `combined_prevalence_per_1000`: Combined identified prevalence per 1,000 children.
- `site_range_min_per_1000`: Minimum reported prevalence across ADDM sites.
- `site_range_max_per_1000`: Maximum reported prevalence across ADDM sites.
- `about_1_in_x_children`: CDC-reported approximate 1 in X interpretation.
- `prevalence_percent`: Converted percent from per-1,000 prevalence.

## global_autism_summary_metrics.csv

- `metric`: Metric name.
- `value`: Central estimate.
- `lower_bound`: Lower 95% uncertainty interval when available.
- `upper_bound`: Upper 95% uncertainty interval when available.
- `unit`: Unit of measurement.
- `year`: Year or study period.
- `source`: Source name.
- `notes`: Interpretation notes.
- `source_url`: URL for source verification.

## risk_factors_and_misinformation_guardrails.csv

Separates associated factors from unsupported causal claims. This file is designed to protect the project from misinformation and stigma.

## intervention_evidence_summary.csv

Summarizes evidence-aligned intervention categories and implementation takeaways. It does not prescribe individual medical care.
