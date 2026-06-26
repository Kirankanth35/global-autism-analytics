import pandas as pd
import numpy as np
from .utils import PROCESSED, TABLES

def build_features(data):
    cdc = data['cdc_addm'].copy()
    cdc = cdc.sort_values('surveillance_year')
    cdc['absolute_change_per_1000'] = cdc['combined_prevalence_per_1000'].diff()
    cdc['percent_change_from_previous'] = cdc['combined_prevalence_per_1000'].pct_change() * 100
    cdc['index_2000_equals_100'] = cdc['combined_prevalence_per_1000'] / cdc['combined_prevalence_per_1000'].iloc[0] * 100
    cdc['site_range_width_per_1000'] = cdc['site_range_max_per_1000'] - cdc['site_range_min_per_1000']
    cdc['estimated_children_per_100k'] = cdc['combined_prevalence_per_1000'] * 100
    cdc.to_csv(PROCESSED / 'cdc_addm_prevalence_features.csv', index=False)
    cdc.to_csv(TABLES / 'cdc_addm_prevalence_features.csv', index=False)

    global_metrics = data['global_metrics'].copy()
    global_metrics['has_uncertainty_interval'] = global_metrics['lower_bound'].notna() & global_metrics['upper_bound'].notna()
    global_metrics.to_csv(PROCESSED / 'global_metric_catalog.csv', index=False)
    global_metrics.to_csv(TABLES / 'global_metric_catalog.csv', index=False)

    # Simple executive KPI table
    kpis = pd.DataFrame([
        ['Global autistic people estimate', '61.8M', 'GBD 2021'],
        ['Worldwide prevalence estimate', '1 in 127 people', 'WHO / GBD 2021'],
        ['U.S. ADDM 8-year-olds', '1 in 31 children', 'CDC 2022 tracking data'],
        ['Global DALYs', '11.5M', 'GBD 2021'],
        ['ASD-linked genes from WGS study', '134 genes', 'MSSNG / Cell study press release'],
        ['Evidence-based goal', 'Support, early intervention, inclusion', 'WHO / CDC / NICHD'],
    ], columns=['kpi','value','source'])
    kpis.to_csv(PROCESSED / 'executive_kpis.csv', index=False)
    kpis.to_csv(TABLES / 'executive_kpis.csv', index=False)

    return {'cdc_features': cdc, 'global_metrics': global_metrics, 'executive_kpis': kpis}
