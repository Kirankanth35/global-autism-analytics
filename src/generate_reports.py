from .utils import REPORTS, FIGURES, MAPS
from datetime import date
import pandas as pd

def write_reports(data, features, analysis):
    summary = analysis['trend_summary']
    latest = analysis['cdc_modeled'].iloc[-1]
    cagr = summary.loc[summary.metric.eq('approx_cagr_percent'),'value'].iloc[0]
    report = f"""# Executive Summary: Global Autism Spectrum Disorder Analytics

Generated: {date.today().isoformat()}

## Purpose

This project converts trusted public autism data into a Business Analyst portfolio project focused on prevalence, public health burden, evidence-based support, data gaps, and misinformation prevention.

## Key Findings

1. **Global burden is large and lifelong.** GBD 2021 estimated **61.8 million** autistic people globally, with a 95% uncertainty interval of 52.1 million to 72.7 million.
2. **The latest WHO fact sheet reports an estimated worldwide prevalence of about 1 in 127 people in 2021.** Reported prevalence varies across studies and many low- and middle-income countries still lack strong data.
3. **CDC ADDM identified prevalence among U.S. 8-year-olds increased from {analysis['cdc_modeled'].iloc[0]['combined_prevalence_per_1000']:.1f} per 1,000 in 2000 to {latest['combined_prevalence_per_1000']:.1f} per 1,000 in 2022**, or about **1 in {int(latest['about_1_in_x_children'])}** children in the 2022 sample.
4. **Trend interpretation needs caution.** Higher identified prevalence may reflect awareness, screening, service access, diagnostic criteria, record availability, and true population differences. This project does not claim one simple cause.
5. **There is no verified cure or guaranteed prevention strategy for autism.** The evidence-aligned focus is early identification, individualized supports, family/caregiver support, inclusive education, accessible healthcare, and better research.

## Research Questions

- RQ1: How has identified ASD prevalence among U.S. 8-year-olds changed from 2000 to 2022?
- RQ2: What does current global evidence say about autism prevalence and burden across sex, age, and super-regions?
- RQ3: Which actions are evidence-aligned for improving outcomes without spreading cure/prevention misinformation?

## Recommended Solutions

- Expand early screening and referral pathways.
- Build service capacity across health, education, and social care.
- Improve data coverage in underrepresented countries and communities.
- Reduce stigma and misinformation, especially vaccine misinformation.
- Include autistic people and families in policy, research, and intervention design.
- Track outcomes that matter: communication, quality of life, independence, access, safety, inclusion, caregiver burden, and unmet needs.

## Output Inventory

This project generates PNG charts, PNG static maps, CSV tables, and Markdown reports. It intentionally does **not** generate a single HTML file.
"""
    (REPORTS / 'executive_summary.md').write_text(report)

    data_quality = """# Data Quality and Ethics Report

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
"""
    (REPORTS / 'data_quality_and_ethics_report.md').write_text(data_quality)

    methods = """# Methodology

## Data sources

- CDC ADDM Network prevalence trend table for U.S. 8-year-old children.
- WHO autism fact sheet for global framing, causes, interventions, and vaccine evidence guardrails.
- GBD 2021 / Lancet Psychiatry via PubMed for global prevalence and burden metrics.
- CDC treatment page and NICHD early intervention page for evidence-aligned support categories.
- Autism Speaks MSSNG press release for whole-genome sequencing project context.

## Methods used

1. Descriptive analytics
2. Trend analysis
3. Indexing with 2000 = 100
4. Cycle-over-cycle change analysis
5. Uncertainty interval visualization
6. Evidence cataloging
7. Static geospatial reference mapping
8. Executive reporting
9. Ethical misinformation guardrails

## Why no predictive cure model is included

Autism does not have a verified cure, and unsupported cure/prevention claims can cause harm. This repository avoids misleading prediction models about curing autism. Instead, it focuses on analytics that can improve screening, service planning, support access, research prioritization, and evidence-based decision-making.
"""
    (REPORTS / 'methodology.md').write_text(methods)

    outputs = ['# Output Index', '']
    for path in sorted(FIGURES.glob('*.png')):
        outputs.append(f'- `outputs/figures/{path.name}`')
    for path in sorted(MAPS.glob('*.png')):
        outputs.append(f'- `outputs/maps/{path.name}`')
    (REPORTS / 'output_index.md').write_text('\n'.join(outputs))
