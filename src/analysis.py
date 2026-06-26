import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from .utils import PROCESSED, TABLES

def run_analysis(features):
    cdc = features['cdc_features'].copy()
    latest = cdc.iloc[-1]
    first = cdc.iloc[0]
    total_change = latest['combined_prevalence_per_1000'] - first['combined_prevalence_per_1000']
    relative_change = latest['combined_prevalence_per_1000'] / first['combined_prevalence_per_1000']
    years = latest['surveillance_year'] - first['surveillance_year']
    cagr = (relative_change ** (1/years) - 1) * 100

    X = cdc[['surveillance_year']].values
    y = cdc['combined_prevalence_per_1000'].values
    model = LinearRegression().fit(X, y)
    cdc['linear_trend_predicted_per_1000'] = model.predict(X)
    trend_slope = model.coef_[0]
    r2 = model.score(X, y)
    cdc.to_csv(PROCESSED / 'cdc_trend_model_output.csv', index=False)
    cdc.to_csv(TABLES / 'cdc_trend_model_output.csv', index=False)

    summary = pd.DataFrame([
        ['first_surveillance_year', first['surveillance_year']],
        ['latest_surveillance_year', latest['surveillance_year']],
        ['first_prevalence_per_1000', first['combined_prevalence_per_1000']],
        ['latest_prevalence_per_1000', latest['combined_prevalence_per_1000']],
        ['absolute_change_per_1000', total_change],
        ['relative_multiplier_2000_to_2022', relative_change],
        ['approx_cagr_percent', cagr],
        ['linear_trend_slope_per_1000_per_year', trend_slope],
        ['linear_model_r_squared', r2],
        ['latest_about_1_in_x_children', latest['about_1_in_x_children']],
    ], columns=['metric','value'])
    summary.to_csv(PROCESSED / 'cdc_trend_summary.csv', index=False)
    summary.to_csv(TABLES / 'cdc_trend_summary.csv', index=False)
    return {'cdc_modeled': cdc, 'trend_summary': summary}
