from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]

def test_cdc_addm_file_exists_and_has_latest_2022():
    df = pd.read_csv(ROOT / 'data/raw/cdc_addm_prevalence_trend_2000_2022.csv')
    assert 2022 in set(df['surveillance_year'])
    assert float(df.loc[df['surveillance_year'].eq(2022),'combined_prevalence_per_1000'].iloc[0]) == 32.2

def test_no_html_outputs_are_required():
    assert not any(ROOT.glob('outputs/**/*.html'))
