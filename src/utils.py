from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
PROCESSED = ROOT / 'data' / 'processed'
FIGURES = ROOT / 'outputs' / 'figures'
MAPS = ROOT / 'outputs' / 'maps'
TABLES = ROOT / 'outputs' / 'tables'
REPORTS = ROOT / 'outputs' / 'reports'

for p in [PROCESSED, FIGURES, MAPS, TABLES, REPORTS]:
    p.mkdir(parents=True, exist_ok=True)

COLORS = {
    'primary': '#345995',
    'secondary': '#03CEA4',
    'accent': '#FB4D3D',
    'warning': '#F4B942',
    'purple': '#6A4C93',
    'dark': '#1F2937',
    'muted': '#64748B',
    'bg': '#F7FAFC',
    'panel': '#FFFFFF'
}

def set_theme():
    plt.rcParams.update({
        'figure.facecolor': COLORS['bg'],
        'axes.facecolor': COLORS['panel'],
        'axes.edgecolor': '#CBD5E1',
        'axes.labelcolor': COLORS['dark'],
        'xtick.color': COLORS['muted'],
        'ytick.color': COLORS['muted'],
        'text.color': COLORS['dark'],
        'font.size': 11,
        'axes.titlesize': 16,
        'axes.titleweight': 'bold',
        'axes.labelsize': 11,
        'legend.frameon': False,
        'savefig.dpi': 220,
        'savefig.bbox': 'tight'
    })

def savefig(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(path, bbox_inches='tight', dpi=220, facecolor=plt.gcf().get_facecolor())
    plt.close()

def add_source_note(ax, note):
    ax.text(0, -0.18, note, transform=ax.transAxes, fontsize=8.5, color=COLORS['muted'], va='top')

def label_bars(ax, fmt='{:.1f}', dy=0.5):
    for p in ax.patches:
        h = p.get_height()
        if np.isfinite(h):
            ax.text(p.get_x()+p.get_width()/2, h+dy, fmt.format(h), ha='center', va='bottom', fontsize=9, color=COLORS['dark'])
