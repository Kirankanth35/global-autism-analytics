import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from .utils import MAPS, COLORS, set_theme, savefig, add_source_note

set_theme()

def world_node_map(data):
    pts = data['world_points']
    fig, ax = plt.subplots(figsize=(14,7))
    ax.set_facecolor('#EAF2F8')
    ax.add_patch(Rectangle((-180,-60),360,145,facecolor='#EAF2F8',edgecolor='none'))
    # simple continent placeholders for a clean static map without external shapefiles
    continents = [(-165,15,70,55,'North America'),(-85,-55,55,70,'South America'),(-15,35,70,35,'Europe'),(-20,-35,60,70,'Africa'),(40,5,120,60,'Asia'),(110,-45,50,35,'Australia')]
    for x,y,w,h,name in continents:
        ax.add_patch(Rectangle((x,y),w,h,facecolor='white',edgecolor='#CBD5E1',alpha=.75,linewidth=1))
        ax.text(x+w/2,y+h/2,name,ha='center',va='center',fontsize=9,color=COLORS['muted'])
    sizes = pts['value'].apply(lambda v: max(120, min(1200, float(v)*8 if float(v)<1000 else 900)))
    ax.scatter(pts['longitude'], pts['latitude'], s=sizes, color=COLORS['accent'], alpha=.72, edgecolor=COLORS['dark'], linewidth=1.2)
    for _, r in pts.iterrows():
        ax.text(r['longitude']+4, r['latitude']+3, r['node'], fontsize=9, fontweight='bold')
    ax.set_xlim(-180,180); ax.set_ylim(-60,85)
    ax.set_xlabel('Longitude'); ax.set_ylabel('Latitude')
    ax.set_title('Global Autism Analytics Map: Key Data Nodes and Surveillance Gaps')
    ax.grid(alpha=.2)
    add_source_note(ax,'Map is a static analytic reference map. Point locations are approximate nodes, not country-level prevalence estimates. Sources: WHO, GBD 2021, CDC.')
    savefig(MAPS / '01_global_autism_data_nodes_map.png')

def us_addm_map(data):
    pts = data['us_addm_points']
    fig, ax = plt.subplots(figsize=(12,7))
    ax.set_facecolor('#F0F9FF')
    # approximate continental US frame + Puerto Rico inset label
    ax.add_patch(Rectangle((-125,24),58,26,facecolor='white',edgecolor='#CBD5E1',alpha=.8))
    ax.scatter(pts['longitude'], pts['latitude'], s=120, color=COLORS['primary'], alpha=.8, edgecolor='white', linewidth=1.2)
    for _, r in pts.iterrows():
        ax.text(r['longitude']+.4, r['latitude']+.3, r['site_label'], fontsize=8)
    ax.set_xlim(-130,-60); ax.set_ylim(15,52)
    ax.set_xlabel('Longitude'); ax.set_ylabel('Latitude')
    ax.set_title('Approximate CDC ADDM Network Map Points Used for 2022 Surveillance Context')
    ax.grid(alpha=.2)
    add_source_note(ax,'Approximate points for visualization only. ADDM prevalence estimates are community-based and not state-wide rates.')
    savefig(MAPS / '02_us_addm_approximate_site_points_map.png')

def create_maps(data):
    world_node_map(data)
    us_addm_map(data)
