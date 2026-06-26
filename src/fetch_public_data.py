"""Optional online fetch utilities.

The repository ships with curated source-backed CSV files so the project can run offline.
If you have internet access, this module can be extended to fetch live data from CDC Socrata,
WHO, IHME/GBD exports, or other public APIs. Do not overwrite curated data without checking
source definitions and licenses.
"""
from pathlib import Path
import requests

CDC_PREVALENCE_STUDIES_CSV = 'https://data.cdc.gov/resource/9mw4-6adp.csv?$limit=50000'

def fetch_cdc_prevalence_studies(out_path: str | Path):
    out_path = Path(out_path)
    r = requests.get(CDC_PREVALENCE_STUDIES_CSV, timeout=60)
    r.raise_for_status()
    out_path.write_bytes(r.content)
    return out_path
