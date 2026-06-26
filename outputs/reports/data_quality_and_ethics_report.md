# Data Quality and Ethics Report

## What this project can do

- Summarize trusted public autism data from WHO, CDC, GBD/PubMed, NICHD, and selected autism research sources.
- Show U.S. ADDM trends using CDC-published combined prevalence estimates.
- Visualize global burden metrics with uncertainty intervals.
- Create an evidence guardrail separating associated factors from unsupported cure or vaccine claims.
- Provide a reproducible Python-only repository structure for portfolio and public health analytics.

## What this project cannot do

- It cannot collect literally every autism dataset in the world in one offline run.
- It cannot diagnose autism or recommend individual medical care.
- It cannot claim to cure autism.
- It cannot prove causes from prevalence trends alone.
- It cannot replace clinicians, epidemiologists, autistic-led research, or public health agencies.

## Precision rules

- Every numeric metric in the raw CSV catalog includes a source URL.
- Where uncertainty intervals are available, they are stored in lower_bound and upper_bound columns.
- Approximate map coordinates are explicitly marked as approximate visualization points.
- Associated risk factors are not presented as deterministic causes.
- Vaccine misinformation is explicitly guarded against using WHO evidence statements.

## Ethical language

This project uses identity-respecting language and avoids stigma. Autism is presented as a neurodevelopmental condition with diverse abilities and needs. The goal is not to erase autistic identity, but to improve access, safety, inclusion, communication supports, health, education, and quality of life.
