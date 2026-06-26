from .utils import RAW
import pandas as pd

def load_all():
    return {
        'cdc_addm': pd.read_csv(RAW / 'cdc_addm_prevalence_trend_2000_2022.csv'),
        'global_metrics': pd.read_csv(RAW / 'global_autism_summary_metrics.csv'),
        'risk_factors': pd.read_csv(RAW / 'risk_factors_and_misinformation_guardrails.csv'),
        'interventions': pd.read_csv(RAW / 'intervention_evidence_summary.csv'),
        'research_questions': pd.read_csv(RAW / 'research_questions.csv'),
        'sources': pd.read_csv(RAW / 'source_catalog.csv'),
        'world_points': pd.read_csv(RAW / 'global_map_nodes.csv'),
        'us_addm_points': pd.read_csv(RAW / 'us_addm_map_points_approx.csv'),
    }
