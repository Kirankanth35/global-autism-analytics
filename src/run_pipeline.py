from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src.load_data import load_all
from src.build_features import build_features
from src.analysis import run_analysis
from src.visualize import create_all
from src.maps import create_maps
from src.generate_reports import write_reports


def main():
    data = load_all()
    features = build_features(data)
    analysis = run_analysis(features)
    create_all(data, features, analysis)
    create_maps(data)
    write_reports(data, features, analysis)
    print('Pipeline complete. Check outputs/figures, outputs/maps, outputs/tables, and outputs/reports.')

if __name__ == '__main__':
    main()
