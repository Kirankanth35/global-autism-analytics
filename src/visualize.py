import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
from .utils import FIGURES, COLORS, set_theme, savefig, add_source_note, label_bars

set_theme()

def fig_kpi_dashboard(data, features):
    kpis = features['executive_kpis']
    fig, ax = plt.subplots(figsize=(15, 8.5))
    ax.axis('off')
    fig.suptitle('Global Autism Spectrum Disorder Analytics | Executive KPI Snapshot', fontsize=22, fontweight='bold', x=0.5, y=0.96)
    subtitle = 'Evidence-first analytics for prevalence, burden, early support, and ethical public health action'
    ax.text(0.5, 0.90, subtitle, ha='center', fontsize=12.5, color=COLORS['muted'], transform=ax.transAxes)
    xs = [0.05, 0.37, 0.69, 0.05, 0.37, 0.69]
    ys = [0.63, 0.63, 0.63, 0.30, 0.30, 0.30]
    cols = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], COLORS['purple'], COLORS['warning'], COLORS['dark']]
    for i, row in kpis.iterrows():
        x,y = xs[i], ys[i]
        card = FancyBboxPatch((x, y), 0.26, 0.21, boxstyle='round,pad=0.02,rounding_size=0.03',
                              linewidth=1.2, edgecolor='#D6E0EA', facecolor='white', transform=ax.transAxes)
        ax.add_patch(card)
        ax.add_patch(Circle((x+0.035,y+0.155),0.025,color=cols[i],transform=ax.transAxes, alpha=.95))
        value_text = str(row['value'])
        if value_text == 'Support, early intervention, inclusion':
            value_text = 'Support + inclusion'
        font_size = 21 if len(value_text) <= 18 else 16
        ax.text(x+0.075, y+0.145, value_text, fontsize=font_size, fontweight='bold', color=cols[i], transform=ax.transAxes)
        ax.text(x+0.03, y+0.085, row['kpi'], fontsize=10.5, fontweight='bold', transform=ax.transAxes, wrap=True)
        ax.text(x+0.03, y+0.040, row['source'], fontsize=9, color=COLORS['muted'], transform=ax.transAxes)
    ax.text(0.5, 0.08, 'Important: autism has no verified cure or guaranteed prevention. This project focuses on early support, access, inclusion, and better data.',
            ha='center', fontsize=12, color=COLORS['accent'], fontweight='bold', transform=ax.transAxes)
    savefig(FIGURES / '00_executive_kpi_dashboard.png')

def fig_cdc_trend(analysis):
    cdc = analysis['cdc_modeled']
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(cdc['surveillance_year'], cdc['combined_prevalence_per_1000'], marker='o', linewidth=3, color=COLORS['primary'], label='CDC ADDM combined prevalence')
    ax.plot(cdc['surveillance_year'], cdc['linear_trend_predicted_per_1000'], linestyle='--', linewidth=2.5, color=COLORS['accent'], label='Linear trend')
    ax.fill_between(cdc['surveillance_year'], cdc['site_range_min_per_1000'], cdc['site_range_max_per_1000'], color=COLORS['primary'], alpha=0.12, label='Range across ADDM sites')
    ax.set_title('U.S. CDC ADDM ASD Prevalence Trend Among 8-Year-Old Children')
    ax.set_ylabel('Identified prevalence per 1,000 children')
    ax.set_xlabel('Surveillance year')
    ax.grid(axis='y', alpha=.25)
    ax.legend(loc='upper left')
    add_source_note(ax, 'Source: CDC ADDM Network Data and Statistics on ASD, 2000-2022 surveillance years.')
    savefig(FIGURES / '01_cdc_addm_prevalence_trend.png')

def fig_one_in_x(analysis):
    cdc = analysis['cdc_modeled']
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(cdc['surveillance_year'], cdc['about_1_in_x_children'], marker='o', linewidth=3, color=COLORS['purple'])
    ax.invert_yaxis()
    ax.set_title('CDC ADDM “About 1 in X Children” Trend')
    ax.set_ylabel('About 1 in X children (lower means higher identified prevalence)')
    ax.set_xlabel('Surveillance year')
    ax.grid(axis='y', alpha=.25)
    for _, r in cdc.iterrows():
        ax.text(r['surveillance_year'], r['about_1_in_x_children']+2.5, f"1 in {int(r['about_1_in_x_children'])}", ha='center', fontsize=8)
    add_source_note(ax, 'Source: CDC ADDM Network combined data from all sites.')
    savefig(FIGURES / '02_cdc_one_in_x_trend.png')

def fig_yoy_change(analysis):
    cdc = analysis['cdc_modeled'].dropna(subset=['percent_change_from_previous'])
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.bar(cdc['surveillance_year'].astype(str), cdc['percent_change_from_previous'], color=COLORS['secondary'])
    ax.axhline(0, color=COLORS['dark'], linewidth=1)
    ax.set_title('Change in Identified ASD Prevalence From Previous CDC ADDM Cycle')
    ax.set_ylabel('Percent change from previous surveillance cycle')
    ax.set_xlabel('Surveillance year')
    ax.grid(axis='y', alpha=.25)
    label_bars(ax, fmt='{:.0f}%', dy=1.0)
    add_source_note(ax, 'Computed from CDC ADDM combined prevalence per 1,000 children.')
    savefig(FIGURES / '03_cdc_cycle_change_percent.png')

def fig_site_range(analysis):
    cdc = analysis['cdc_modeled']
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.vlines(cdc['surveillance_year'], cdc['site_range_min_per_1000'], cdc['site_range_max_per_1000'], color=COLORS['muted'], linewidth=4, alpha=.55)
    ax.scatter(cdc['surveillance_year'], cdc['combined_prevalence_per_1000'], s=80, color=COLORS['accent'], label='Combined prevalence')
    ax.set_title('Variation Across CDC ADDM Sites')
    ax.set_ylabel('Prevalence per 1,000 children')
    ax.set_xlabel('Surveillance year')
    ax.grid(axis='y', alpha=.25)
    ax.legend()
    add_source_note(ax, 'Range bars show minimum and maximum prevalence estimates across ADDM sites for each surveillance cycle.')
    savefig(FIGURES / '04_cdc_addm_site_range_variability.png')

def fig_global_sex(data):
    gm = data['global_metrics']
    sex = gm[gm['metric'].isin(['Male age-standardized prevalence','Female age-standardized prevalence'])].copy()
    sex['group'] = sex['metric'].str.replace(' age-standardized prevalence','', regex=False)
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.bar(sex['group'], sex['value'], color=[COLORS['primary'], COLORS['secondary']])
    ax.errorbar(sex['group'], sex['value'], yerr=[sex['value']-sex['lower_bound'], sex['upper_bound']-sex['value']], fmt='none', ecolor=COLORS['dark'], capsize=6, linewidth=1.5)
    ax.set_title('Global Age-Standardized Autism Prevalence by Sex, 2021')
    ax.set_ylabel('Prevalence per 100,000 population')
    ax.grid(axis='y', alpha=.25)
    label_bars(ax, fmt='{:.1f}', dy=25)
    add_source_note(ax, 'Source: GBD 2021 / Lancet Psychiatry via PubMed. Error bars are 95% uncertainty intervals.')
    savefig(FIGURES / '05_global_prevalence_by_sex.png')

def fig_dalys(data):
    gm = data['global_metrics']
    rows = gm[gm['metric'].isin(['Global DALY rate','DALY rate: under age 5','DALY rate: under age 20','DALY rate: age 20+'])].copy()
    rows['label'] = rows['metric'].replace({'Global DALY rate':'Global','DALY rate: under age 5':'Under 5','DALY rate: under age 20':'Under 20','DALY rate: age 20+':'20+'})
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.bar(rows['label'], rows['value'], color=[COLORS['primary'], COLORS['warning'], COLORS['secondary'], COLORS['purple']])
    ax.errorbar(rows['label'], rows['value'], yerr=[rows['value']-rows['lower_bound'], rows['upper_bound']-rows['value']], fmt='none', ecolor=COLORS['dark'], capsize=5)
    ax.set_title('Autism Spectrum Disorder DALY Rates by Age Group, 2021')
    ax.set_ylabel('DALYs per 100,000 people')
    ax.grid(axis='y', alpha=.25)
    label_bars(ax, fmt='{:.1f}', dy=6)
    add_source_note(ax, 'Source: GBD 2021 / Lancet Psychiatry via PubMed. DALY = disability-adjusted life year.')
    savefig(FIGURES / '06_global_daly_rates_by_age.png')

def fig_super_region(data):
    gm = data['global_metrics']
    rows = gm[gm['metric'].isin(['Lowest super-region DALY rate','Highest super-region DALY rate'])].copy()
    rows['region'] = ['SE Asia, East Asia & Oceania', 'High-income super-region']
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(rows['region'], rows['value'], color=[COLORS['secondary'], COLORS['accent']])
    ax.errorbar(rows['value'], rows['region'], xerr=[rows['value']-rows['lower_bound'], rows['upper_bound']-rows['value']], fmt='none', ecolor=COLORS['dark'], capsize=5)
    ax.set_title('ASD Burden Difference Across Super-Regions, 2021')
    ax.set_xlabel('DALYs per 100,000 people')
    ax.grid(axis='x', alpha=.25)
    for i, v in enumerate(rows['value']): ax.text(v+3, i, f'{v:.1f}', va='center', fontweight='bold')
    add_source_note(ax, 'Source: GBD 2021 / Lancet Psychiatry via PubMed.')
    savefig(FIGURES / '07_super_region_daly_range.png')

def fig_genomics(data):
    gm = data['global_metrics']
    labels = ['ASD-linked genes','Autistic genomes','Family genomes','Rare variants %','Mito DNA %','Unresolved %']
    metrics = ['MSSNG autism-linked genes','MSSNG autism participant genomes','MSSNG siblings/family genomes','ASD-associated rare variants','Maternally inherited mitochondrial DNA contribution','Unresolved genetic cause share']
    vals = [gm.loc[gm['metric'].eq(m),'value'].iloc[0] for m in metrics]
    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    fig.suptitle('Genomics Context: MSSNG Whole-Genome Sequencing Study Signals', fontsize=20, fontweight='bold')
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['purple'], COLORS['accent'], COLORS['warning'], COLORS['dark']]
    for ax, lab, val, col in zip(axes.flat, labels, vals, colors):
        ax.axis('off')
        ax.add_patch(FancyBboxPatch((0.05,0.10),0.9,0.75,boxstyle='round,pad=.03,rounding_size=.06',facecolor='white',edgecolor='#CBD5E1'))
        display = f'{val:,.0f}' if val >= 1000 else f'{val:g}'
        ax.text(0.5,0.58,display,ha='center',va='center',fontsize=28,fontweight='bold',color=col)
        ax.text(0.5,0.32,lab,ha='center',va='center',fontsize=11,fontweight='bold',wrap=True)
    fig.text(0.5,0.02,'Source: Autism Speaks press release on MSSNG / Cell WGS study. Values are study-context metrics, not general population rates.', ha='center', fontsize=9, color=COLORS['muted'])
    savefig(FIGURES / '08_mssng_genomics_kpi_cards.png')

def fig_risk_factors(data):
    rf = data['risk_factors']
    category_order = ['Associated factor; not deterministic','Associated factor','Associated environmental factor','Medication exposure associated in studies','Not a cause based on extensive research','Not shown to increase autism risk']
    counts = rf.groupby('evidence_category').size().reindex(category_order).dropna()
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.barh(counts.index, counts.values, color=COLORS['primary'])
    ax.set_title('Risk-Factor Evidence Map: Association vs. Misinformation Guardrails')
    ax.set_xlabel('Number of items in project evidence catalog')
    ax.grid(axis='x', alpha=.25)
    for i,v in enumerate(counts.values): ax.text(v+.05, i, str(int(v)), va='center', fontweight='bold')
    add_source_note(ax, 'Source catalog based primarily on WHO fact sheet. Associated factors are not deterministic causes.')
    savefig(FIGURES / '09_risk_factor_evidence_map.png')

def fig_intervention_matrix(data):
    inter = data['interventions']
    cats = inter['intervention_category'].tolist()
    # binary heatmap across dimensions
    dims = ['Can support children','Can support adults','Requires personalization','Evidence/safety review needed','Not a cure']
    matrix = []
    for cat in cats:
        matrix.append([1, 1 if cat in ['Psychological','Pharmacological','Social-relational','Complementary and alternative'] else 0.7, 1, 1 if cat=='Complementary and alternative' else 0.4, 1])
    mat = np.array(matrix)
    fig, ax = plt.subplots(figsize=(13, 8))
    im = ax.imshow(mat, aspect='auto', cmap='YlGnBu', vmin=0, vmax=1)
    ax.set_title('Intervention Planning Matrix: Support Goals, Not Cure Claims')
    ax.set_xticks(range(len(dims))); ax.set_xticklabels(dims, rotation=30, ha='right')
    ax.set_yticks(range(len(cats))); ax.set_yticklabels(cats)
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            ax.text(j, i, 'High' if mat[i,j]>.8 else 'Med', ha='center', va='center', fontsize=8, color='white' if mat[i,j]>.6 else COLORS['dark'])
    fig.colorbar(im, ax=ax, fraction=.035, pad=.02, label='Planning relevance')
    add_source_note(ax, 'Source: CDC treatment categories, WHO psychosocial intervention framing, NICHD early intervention evidence.')
    savefig(FIGURES / '10_intervention_planning_matrix.png')

def fig_research_questions(data):
    rq = data['research_questions']
    fig, ax = plt.subplots(figsize=(15, 8))
    ax.axis('off')
    ax.set_title('Three Research Questions → Analytics Methods → Action Areas', pad=20)
    y = 0.72
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent']]
    for i, row in rq.iterrows():
        ax.add_patch(FancyBboxPatch((0.03, y), 0.94, 0.20, boxstyle='round,pad=.02,rounding_size=.03', facecolor='white', edgecolor='#CBD5E1', transform=ax.transAxes))
        ax.add_patch(Circle((0.08, y+0.10), 0.045, transform=ax.transAxes, color=colors[i]))
        ax.text(0.08, y+0.10, f"RQ{int(row['rq_id'])}", ha='center', va='center', color='white', fontweight='bold', transform=ax.transAxes)
        ax.text(0.14, y+0.14, row['research_question'], fontsize=12.5, fontweight='bold', transform=ax.transAxes)
        ax.text(0.14, y+0.085, 'Method: ' + row['method'], fontsize=10.5, color=COLORS['muted'], transform=ax.transAxes)
        ax.text(0.14, y+0.040, 'Solution area: ' + row['recommended_solution_area'], fontsize=10.5, color=COLORS['dark'], transform=ax.transAxes)
        y -= 0.27
    savefig(FIGURES / '11_research_questions_roadmap.png')

def fig_cure_guardrail():
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.axis('off')
    ax.set_title('Evidence Guardrail: Replace “Cure” Claims With Support, Access, and Inclusion', pad=20)
    left = FancyBboxPatch((0.05,0.20),0.38,0.55,boxstyle='round,pad=.03,rounding_size=.04',facecolor='#FEE2E2',edgecolor='#FCA5A5',transform=ax.transAxes)
    right = FancyBboxPatch((0.57,0.20),0.38,0.55,boxstyle='round,pad=.03,rounding_size=.04',facecolor='#DCFCE7',edgecolor='#86EFAC',transform=ax.transAxes)
    ax.add_patch(left); ax.add_patch(right)
    ax.text(0.24,0.67,'Avoid',ha='center',fontsize=20,fontweight='bold',color='#991B1B',transform=ax.transAxes)
    ax.text(0.24,0.52,'Unverified cure claims\nBlaming families\nVaccine misinformation\nOne-size-fits-all treatment\nIgnoring autistic voices',ha='center',va='center',fontsize=12,transform=ax.transAxes)
    ax.text(0.76,0.67,'Build',ha='center',fontsize=20,fontweight='bold',color='#166534',transform=ax.transAxes)
    ax.text(0.76,0.52,'Early screening\nEvidence-based supports\nCaregiver training\nInclusive education\nBetter surveillance\nAccessible services',ha='center',va='center',fontsize=12,transform=ax.transAxes)
    ax.annotate('', xy=(0.56,0.48), xytext=(0.44,0.48), arrowprops=dict(arrowstyle='->', lw=3, color=COLORS['dark']), transform=ax.transAxes)
    ax.text(0.5,0.10,'This project is built for ethical analytics: communicate evidence, uncertainty, and action without stigma.', ha='center', fontsize=11, color=COLORS['muted'], transform=ax.transAxes)
    savefig(FIGURES / '12_no_cure_support_guardrail.png')

def fig_data_pipeline():
    fig, ax = plt.subplots(figsize=(15, 7))
    ax.axis('off')
    ax.set_title('Python-Only Structured Analytics Pipeline', pad=20)
    stages = [
        ('Sources','WHO\nCDC\nGBD\nNICHD\nMSSNG'),
        ('Raw Data','CSV catalogs\nprevalence\nburden\ninterventions'),
        ('Processing','clean\nvalidate\nfeatures\ntrend model'),
        ('Analysis','RQs\ntrend\nuncertainty\nrisk index'),
        ('Outputs','PNG charts\nCSV tables\nMarkdown reports\nNo HTML')
    ]
    xs = np.linspace(0.08, 0.82, len(stages))
    for i,(title,body) in enumerate(stages):
        ax.add_patch(FancyBboxPatch((xs[i],0.35),0.16,0.30,boxstyle='round,pad=.02,rounding_size=.04',facecolor='white',edgecolor='#CBD5E1',transform=ax.transAxes))
        ax.text(xs[i]+0.08,0.58,title,ha='center',fontsize=15,fontweight='bold',color=COLORS['primary'],transform=ax.transAxes)
        ax.text(xs[i]+0.08,0.45,body,ha='center',va='center',fontsize=10.5,transform=ax.transAxes)
        if i < len(stages)-1:
            ax.annotate('', xy=(xs[i+1]-0.02,0.50), xytext=(xs[i]+0.18,0.50), arrowprops=dict(arrowstyle='->', lw=2.5, color=COLORS['secondary']), transform=ax.transAxes)
    savefig(FIGURES / '13_pipeline_architecture.png')

def fig_dashboard_combo(analysis, data):
    cdc = analysis['cdc_modeled']
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2,2, height_ratios=[1,1], wspace=.25, hspace=.35)
    ax1 = fig.add_subplot(gs[0,0])
    ax1.plot(cdc['surveillance_year'], cdc['combined_prevalence_per_1000'], marker='o', color=COLORS['primary'], linewidth=3)
    ax1.set_title('CDC prevalence per 1,000')
    ax1.grid(axis='y', alpha=.25)
    ax2 = fig.add_subplot(gs[0,1])
    gm = data['global_metrics']
    sex = gm[gm['metric'].isin(['Male age-standardized prevalence','Female age-standardized prevalence'])].copy()
    sex['group']=['Male','Female']
    ax2.bar(sex['group'], sex['value'], color=[COLORS['primary'], COLORS['secondary']])
    ax2.set_title('Global prevalence by sex')
    ax2.grid(axis='y', alpha=.25)
    ax3 = fig.add_subplot(gs[1,0])
    ax3.bar(cdc['surveillance_year'].astype(str), cdc['site_range_width_per_1000'], color=COLORS['warning'])
    ax3.set_title('ADDM site range width')
    ax3.tick_params(axis='x', rotation=45)
    ax3.grid(axis='y', alpha=.25)
    ax4 = fig.add_subplot(gs[1,1])
    rows = gm[gm['metric'].isin(['Global DALY rate','DALY rate: under age 5','DALY rate: under age 20','DALY rate: age 20+'])].copy()
    rows['label']=['Global','Under 5','Under 20','20+']
    ax4.bar(rows['label'], rows['value'], color=[COLORS['primary'], COLORS['accent'], COLORS['secondary'], COLORS['purple']])
    ax4.set_title('DALY rates by age')
    ax4.grid(axis='y', alpha=.25)
    fig.suptitle('Autism Analytics Dashboard | Prevalence, Variability, Burden', fontsize=22, fontweight='bold')
    fig.text(.5,.02,'Sources: CDC ADDM Network; GBD 2021 via PubMed; WHO fact sheet. Static Python dashboard inspired by data visualization best practices.', ha='center', color=COLORS['muted'], fontsize=9)
    savefig(FIGURES / '14_tableau_style_static_dashboard.png')

def fig_source_landscape(data):
    src = data['sources']
    categories = ['Prevalence','Burden','Intervention','Genomics','Clinical','Visualization']
    matrix = np.zeros((len(src), len(categories)))
    for i, r in src.iterrows():
        text=(r['source_name']+' '+r['how_used']).lower()
        for j,c in enumerate(categories):
            if c.lower() in text or (c=='Burden' and 'gbd' in text) or (c=='Genomics' and 'genom' in text) or (c=='Clinical' and 'clinic' in text) or (c=='Visualization' and 'visual' in text) or (c=='Intervention' and ('intervention' in text or 'treatment' in text)):
                matrix[i,j]=1
    fig, ax = plt.subplots(figsize=(12,8))
    im = ax.imshow(matrix, aspect='auto', cmap='Greens', vmin=0, vmax=1)
    ax.set_title('Source Landscape: What Each Source Contributes')
    ax.set_xticks(range(len(categories))); ax.set_xticklabels(categories, rotation=30, ha='right')
    ax.set_yticks(range(len(src))); ax.set_yticklabels(src['source_name'], fontsize=8)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            ax.text(j,i,'✓' if matrix[i,j] else '',ha='center',va='center',fontsize=11,color=COLORS['dark'])
    add_source_note(ax,'Source catalog included in data/raw/source_catalog.csv.')
    savefig(FIGURES / '15_source_landscape_matrix.png')

def fig_actions_priority():
    actions = pd.DataFrame({
        'action':['Early screening access','Evidence-based services','Caregiver support','School inclusion','Healthcare access','Data surveillance','Misinformation prevention','Autistic-led design'],
        'impact':[9,9,8,8,8,7,7,9],
        'feasibility':[7,6,8,7,6,5,8,7]
    })
    fig, ax = plt.subplots(figsize=(10,8))
    ax.scatter(actions['feasibility'], actions['impact'], s=(actions['impact']+actions['feasibility'])*45, color=COLORS['secondary'], alpha=.75, edgecolors=COLORS['dark'])
    for _, r in actions.iterrows():
        ax.text(r['feasibility']+.08, r['impact']+.05, r['action'], fontsize=9)
    ax.set_xlim(4,10); ax.set_ylim(6,10)
    ax.set_xlabel('Feasibility')
    ax.set_ylabel('Potential impact')
    ax.set_title('Action Priority Matrix for Autism Support and Public Health Analytics')
    ax.grid(alpha=.25)
    ax.axhline(8, color=COLORS['muted'], linestyle='--', alpha=.4)
    ax.axvline(7, color=COLORS['muted'], linestyle='--', alpha=.4)
    add_source_note(ax,'Scores are project prioritization weights for planning, not clinical evidence scores.')
    savefig(FIGURES / '16_action_priority_matrix.png')

def fig_prevalence_index(analysis):
    cdc=analysis['cdc_modeled']
    fig, ax=plt.subplots(figsize=(12,7))
    ax.fill_between(cdc['surveillance_year'], 100, cdc['index_2000_equals_100'], color=COLORS['primary'], alpha=.18)
    ax.plot(cdc['surveillance_year'], cdc['index_2000_equals_100'], color=COLORS['primary'], linewidth=3, marker='o')
    ax.axhline(100, color=COLORS['dark'], linewidth=1)
    ax.set_title('Identified ASD Prevalence Index: 2000 = 100')
    ax.set_ylabel('Index value')
    ax.set_xlabel('Surveillance year')
    ax.grid(axis='y', alpha=.25)
    add_source_note(ax,'Computed from CDC ADDM combined prevalence per 1,000 children. Rising identification can reflect multiple factors, including awareness/screening/access/criteria, not a simple causal epidemic claim.')
    savefig(FIGURES / '17_cdc_prevalence_index_2000_equals_100.png')

def create_all(data, features, analysis):
    fig_kpi_dashboard(data, features)
    fig_cdc_trend(analysis)
    fig_one_in_x(analysis)
    fig_yoy_change(analysis)
    fig_site_range(analysis)
    fig_global_sex(data)
    fig_dalys(data)
    fig_super_region(data)
    fig_genomics(data)
    fig_risk_factors(data)
    fig_intervention_matrix(data)
    fig_research_questions(data)
    fig_cure_guardrail()
    fig_data_pipeline()
    fig_dashboard_combo(analysis, data)
    fig_source_landscape(data)
    fig_actions_priority()
    fig_prevalence_index(analysis)
