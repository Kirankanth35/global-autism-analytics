# Global Autism Spectrum Disorder Analytics

**A Python-only, evidence-first Business Analytics project analyzing autism prevalence, global burden, U.S. CDC trends, early intervention, genomics context, risk-factor evidence, service gaps, misinformation guardrails, and public health action.**

This repository was built as a portfolio-quality analytics project for **Business Analyst, Data Analyst, BI Analyst, Healthcare Analytics, Public Health Analytics, and entry-level Data Science roles**. It uses only Python to produce structured CSV tables, Markdown reports, static PNG dashboards, static PNG maps, and executive-ready visual storytelling.

> **Important medical and ethics note:** Autism spectrum disorder does **not** have a verified cure, and there is no guaranteed prevention strategy. This repository does not claim to cure autism, diagnose autism, or replace medical care. The goal is to use data responsibly to improve awareness, early identification, access to evidence-based supports, caregiver support, inclusive education, research prioritization, and public health planning.

---

## Why this project matters

Autism is not just a clinical topic. It is also a public health, education, workforce, family support, healthcare access, policy, data equity, and human rights topic.

The World Health Organization describes autism spectrum disorders as a diverse group of conditions related to brain development. The abilities and needs of autistic people vary widely and can evolve over time. Some autistic people can live independently, while others need lifelong care and support. Care also needs community and societal action for accessibility, inclusion, and support.

From an analytics perspective, autism data matters because leaders need to understand:

- how many children and adults may need services;
- where screening and diagnosis capacity may be insufficient;
- how prevalence estimates have changed over time;
- how much uncertainty exists in global estimates;
- which populations may be undercounted;
- what support categories are evidence-aligned;
- where misinformation can cause harm;
- how data can guide better public health and education planning.

This project is designed to transform autism-related evidence into **decision-ready analytics**.

---

## Project goals

The main goals are to:

1. Build a clean Python analytics repository using trusted public sources.
2. Summarize the latest high-level global autism prevalence and burden data.
3. Analyze U.S. CDC ADDM prevalence trends from 2000 to 2022.
4. Create clear, executive-ready charts and static maps.
5. Separate evidence-based support from unsupported cure and prevention claims.
6. Define three strong research questions and produce analytics outputs for each.
7. Build a GitHub repository that is professional, organized, reproducible, ethical, and recruiter-ready.

---

## Key data points included

### Global metrics

- GBD 2021 estimated **61.8 million** autistic people globally, with a 95% uncertainty interval of **52.1 million to 72.7 million**.
- The global estimate is approximately **1 in 127 people** in 2021.
- Global age-standardized prevalence was estimated at **788.3 per 100,000 people**.
- Male age-standardized prevalence was estimated at **1064.7 per 100,000 males**.
- Female age-standardized prevalence was estimated at **508.1 per 100,000 females**.
- Autism spectrum disorder accounted for **11.5 million DALYs** globally in 2021.
- Autism spectrum disorder ranked within the **top-ten causes of non-fatal health burden for people younger than 20 years**.

### U.S. CDC ADDM metrics

- CDC ADDM reported that about **1 in 31** 8-year-old children were identified with ASD in 2022 tracking data from 16 U.S. communities.
- The combined identified prevalence increased from **6.7 per 1,000 children in 2000** to **32.2 per 1,000 children in 2022**.
- CDC also reports that ASD occurs across racial, ethnic, and socioeconomic groups, and is more than three times more common among boys than girls.

### Genomics context

- The Autism Speaks MSSNG whole-genome sequencing study context includes **over 7,000 individuals with autism** plus **13,000 siblings and family members**.
- The study reported **134 genes linked with ASD**.
- Rare variants were reported in about **14%** of participants with autism.
- Maternally inherited mitochondrial DNA was reported to account for **2%** of autism in the study context.
- The genetic cause remains unresolved for about **85%** of autistic individuals in the study context.

---

## Three research questions

### Research Question 1

**How has identified ASD prevalence among U.S. 8-year-old children changed from 2000 to 2022, and what does that imply for screening and service capacity?**

Why it matters:

CDC ADDM estimates are widely used for public health awareness and service planning. A rising identified prevalence can increase demand for diagnostic services, early intervention, school supports, healthcare access, trained professionals, and family resources.

Methods:

- CDC ADDM trend analysis
- cycle-over-cycle percent change
- 2000 = 100 prevalence index
- site range variability analysis
- trend model summary

Outputs:

- `outputs/figures/01_cdc_addm_prevalence_trend.png`
- `outputs/figures/02_cdc_one_in_x_trend.png`
- `outputs/figures/03_cdc_cycle_change_percent.png`
- `outputs/figures/04_cdc_addm_site_range_variability.png`
- `outputs/figures/17_cdc_prevalence_index_2000_equals_100.png`
- `outputs/tables/cdc_trend_summary.csv`

Potential solution areas:

- increase screening access;
- train more diagnostic professionals;
- shorten evaluation waitlists;
- improve special education and early intervention capacity;
- improve transition services for adolescents and adults;
- improve data collection consistency across communities.

---

### Research Question 2

**What does current global evidence say about autism prevalence and burden across sex, age group, and super-region?**

Why it matters:

Global prevalence and burden estimates are essential for international service planning. But global autism data is uneven. Many low- and middle-income countries still have limited surveillance data, meaning millions of autistic people may be undercounted or underserved.

Methods:

- global KPI summary
- uncertainty interval visualization
- sex comparison
- age-group DALY comparison
- super-region burden comparison
- source landscape matrix
- global data-node map

Outputs:

- `outputs/figures/00_executive_kpi_dashboard.png`
- `outputs/figures/05_global_prevalence_by_sex.png`
- `outputs/figures/06_global_daly_rates_by_age.png`
- `outputs/figures/07_super_region_daly_range.png`
- `outputs/figures/15_source_landscape_matrix.png`
- `outputs/maps/01_global_autism_data_nodes_map.png`

Potential solution areas:

- expand global surveillance;
- improve data coverage in underrepresented regions;
- fund culturally appropriate screening tools;
- invest in early childhood services;
- track outcomes beyond diagnosis, including quality of life and access.

---

### Research Question 3

**Which actions are evidence-aligned for improving outcomes without spreading cure, prevention, or vaccine misinformation?**

Why it matters:

Autism misinformation can harm families, reduce vaccine confidence, delay evidence-based supports, and create stigma. Analytics should not only visualize data; it should protect the public from misleading interpretations.

Methods:

- risk-factor evidence catalog
- intervention category matrix
- misinformation guardrail infographic
- action priority matrix
- data quality and ethics report

Outputs:

- `outputs/figures/09_risk_factor_evidence_map.png`
- `outputs/figures/10_intervention_planning_matrix.png`
- `outputs/figures/12_no_cure_support_guardrail.png`
- `outputs/figures/16_action_priority_matrix.png`
- `outputs/reports/data_quality_and_ethics_report.md`

Potential solution areas:

- communicate that associated factors are not deterministic causes;
- communicate that vaccines are not shown to cause autism;
- promote early diagnosis and evidence-based interventions;
- improve caregiver training and community supports;
- include autistic people in research and policy decisions;
- avoid cure language and stigma.

---

## Repository structure

```text
global_autism_analytics_python_project/
│
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── raw/
│   │   ├── cdc_addm_prevalence_trend_2000_2022.csv
│   │   ├── global_autism_summary_metrics.csv
│   │   ├── intervention_evidence_summary.csv
│   │   ├── risk_factors_and_misinformation_guardrails.csv
│   │   ├── research_questions.csv
│   │   ├── source_catalog.csv
│   │   ├── global_map_nodes.csv
│   │   └── us_addm_map_points_approx.csv
│   │
│   └── processed/
│       ├── cdc_addm_prevalence_features.csv
│       ├── cdc_trend_model_output.csv
│       ├── cdc_trend_summary.csv
│       ├── executive_kpis.csv
│       └── global_metric_catalog.csv
│
├── src/
│   ├── run_pipeline.py
│   ├── load_data.py
│   ├── build_features.py
│   ├── analysis.py
│   ├── visualize.py
│   ├── maps.py
│   ├── generate_reports.py
│   ├── fetch_public_data.py
│   └── utils.py
│
├── outputs/
│   ├── figures/
│   ├── maps/
│   ├── tables/
│   └── reports/
│
├── docs/
│   ├── data_dictionary.md
│   └── research_design.md
│
└── tests/
    └── test_data_files.py
```

---

## Visualization outputs

The project creates multiple static PNG outputs using Python. It does **not** create an HTML file.

### Executive and dashboard visuals

- `00_executive_kpi_dashboard.png`
- `14_tableau_style_static_dashboard.png`
- `13_pipeline_architecture.png`

### CDC U.S. prevalence visuals

- `01_cdc_addm_prevalence_trend.png`
- `02_cdc_one_in_x_trend.png`
- `03_cdc_cycle_change_percent.png`
- `04_cdc_addm_site_range_variability.png`
- `17_cdc_prevalence_index_2000_equals_100.png`

### Global burden visuals

- `05_global_prevalence_by_sex.png`
- `06_global_daly_rates_by_age.png`
- `07_super_region_daly_range.png`

### Genomics and evidence visuals

- `08_mssng_genomics_kpi_cards.png`
- `09_risk_factor_evidence_map.png`
- `10_intervention_planning_matrix.png`
- `12_no_cure_support_guardrail.png`

### Strategy and planning visuals

- `11_research_questions_roadmap.png`
- `15_source_landscape_matrix.png`
- `16_action_priority_matrix.png`

### Maps

- `outputs/maps/01_global_autism_data_nodes_map.png`
- `outputs/maps/02_us_addm_approximate_site_points_map.png`

---

## How to run the project

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/global-autism-analytics-python-project.git
cd global-autism-analytics-python-project
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # Mac/Linux
# .venv\Scripts\activate       # Windows
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the pipeline

```bash
python src/run_pipeline.py
```

### Step 5: Review outputs

```text
outputs/figures/
outputs/maps/
outputs/tables/
outputs/reports/
```

---

## Business Analyst skills demonstrated

This project demonstrates:

- business problem framing;
- research question design;
- healthcare/public health analytics;
- data cleaning and feature engineering;
- trend analysis;
- KPI design;
- uncertainty communication;
- executive dashboard creation;
- static map visualization;
- evidence cataloging;
- misinformation risk controls;
- Markdown reporting;
- Python project organization;
- GitHub portfolio packaging;
- ethical data storytelling.

---

## Technical skills demonstrated

- Python
- pandas
- NumPy
- Matplotlib
- scikit-learn
- CSV data modeling
- trend analysis
- linear regression
- KPI dashboards
- static geospatial visualization
- Markdown reporting
- reproducible pipelines
- testable repository structure

---

## Important interpretation guidelines

### 1. Rising identified prevalence does not prove one cause

CDC prevalence trends show changes in identified ASD prevalence. Those changes may reflect many factors, including:

- awareness;
- diagnostic criteria;
- screening access;
- education and medical record availability;
- service systems;
- demographic differences;
- true population differences;
- undercounting in previous years.

This project does not claim a single cause for the trend.

### 2. Associated factors are not deterministic causes

Some factors appear more frequently in studies of autistic children or their parents, including advanced parental age, maternal diabetes during pregnancy, prenatal exposure to certain pollutants or heavy metals, prematurity, severe birth complications, low birth weight, and some prenatal medication exposures. These are not deterministic causes and should never be used to blame parents or children.

### 3. Vaccines are not shown to cause autism

WHO states that extensive research has demonstrated that the MMR vaccine does not cause autism and that evidence shows other childhood vaccines do not increase autism risk.

### 4. Autism has no verified cure

The project avoids cure claims. It focuses on evidence-aligned supports, including early identification, psychosocial interventions, individualized therapies, education supports, communication supports, caregiver support, and inclusive systems.

### 5. Autistic people must be included

Autistic people and families should be included in research, policy, services, and analytics design. Data should not be used to stigmatize, exclude, or erase autistic identity.

---

## Solutions recommended by this project

### 1. Improve early screening and referral

Early diagnosis and early intervention are more likely to have long-term positive effects. Screening systems should be accessible, affordable, culturally appropriate, and connected to real services.

### 2. Expand evidence-based supports

Support should focus on communication, daily functioning, well-being, education, social participation, mental health, and quality of life.

### 3. Build service capacity

Higher identified prevalence means more demand for:

- developmental pediatricians;
- psychologists;
- speech-language pathologists;
- occupational therapists;
- special educators;
- behavioral/developmental specialists;
- autism-informed mental health care;
- family navigation services.

### 4. Reduce geographic and demographic data gaps

Many communities and countries lack strong prevalence data. Better surveillance can help governments plan services more fairly.

### 5. Fight misinformation

Analytics should clearly separate evidence from unsupported claims. Public dashboards should warn against vaccine misinformation and unproven cure claims.

### 6. Measure what matters

Future datasets should track:

- wait times for diagnosis;
- age at first concern;
- age at diagnosis;
- age at first service;
- service availability;
- unmet healthcare needs;
- school support access;
- caregiver burden;
- co-occurring conditions;
- mental health outcomes;
- employment and adult support;
- quality of life;
- autistic-reported outcomes.

---

## Future improvements

Possible extensions:

1. Add CDC Socrata live ingestion for the prevalence studies data table.
2. Add state-level autism service access indicators.
3. Add IDEA special education time series.
4. Add Medicaid waiver/service availability indicators.
5. Add wait-time data for diagnosis and therapy access.
6. Add country-level data from IHME/GBD exports if licensed exports are available.
7. Add a Streamlit dashboard in a future version.
8. Add Tableau Public dashboard links as an optional future step.
9. Add natural language processing for autism research publications.
10. Add a systematic evidence-ranking framework for interventions.
11. Add outcome measures defined by autistic people and families.
12. Add GitHub Actions to test and regenerate charts automatically.

---

## Source list

- WHO Autism fact sheet: https://www.who.int/news-room/fact-sheets/detail/autism-spectrum-disorders
- CDC Data and Statistics on ASD: https://www.cdc.gov/autism/data-research/index.html
- CDC Autism Data Visualization Tool: https://www.cdc.gov/autism/data-research/autism-data-visualization-tool.html
- CDC Autism Prevalence Studies Data Table: https://www.cdc.gov/autism/data-research/data-table.html
- CDC Treatment and Intervention for ASD: https://www.cdc.gov/autism/treatment/index.html
- NICHD Early Intervention for Autism: https://www.nichd.nih.gov/health/topics/autism/conditioninfo/treatments/early-intervention
- GBD 2021 / Lancet Psychiatry via PubMed: https://pubmed.ncbi.nlm.nih.gov/39709974/
- Autism Speaks MSSNG WGS press release: https://www.autismspeaks.org/press-release/autism-speaks-mssng-database-provides-data-worlds-largest-autism-whole-genome
- Cleveland Clinic autism overview: https://my.clevelandclinic.org/health/articles/autism
- ABA Centers CDC update article: https://www.abacenters.com/autism-rates-cdc-updates/
- Autism by the Numbers 2025 Annual Report: https://www.autismspeaks.org/autism-numbers-2025-annual-report
- Tableau data visualization examples, used only as design inspiration: https://www.tableau.com/visualization/data-visualization-examples

---

## Portfolio positioning

This project is designed to show that a Business Analyst can work on a sensitive, high-impact topic with:

- empathy;
- precision;
- structured thinking;
- data storytelling;
- evidence discipline;
- ethical guardrails;
- executive communication;
- technical execution.

The goal is not just to make charts. The goal is to turn complex public health data into clear, responsible, actionable insight.

---

## Project owner

**Kiran Kanth Madigani**  
Business Analytics Graduate | SQL | Python | R | Tableau | Power BI | Machine Learning | Data Visualization | Business Intelligence
