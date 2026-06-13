"""
Configuration parameters for EL temporal epidemiology analysis
"""

import os
from pathlib import Path
from datetime import datetime

# ============================================================================
# PROJECT PATHS
# ============================================================================

PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / 'data'
OUTPUT_DIR = PROJECT_ROOT / 'outputs'
NOTEBOOK_DIR = PROJECT_ROOT / 'notebooks'
RESULTS_DIR = PROJECT_ROOT / 'results'

# Create output directories if they don't exist
OUTPUT_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# ============================================================================
# DATA PARAMETERS
# ============================================================================

# NOTIFIABLE DISEASES (NOIDS) DATA
NOIDS_SHEETS = {
    'period_1': '1912-1921',
    'period_2': '1922-1931',
    'period_3': '1932-1942',
}

# Expected EL case counts (manually extracted from NOIDS, verified)
EL_KNOWN_DATA = {
    'Year': [1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 
             1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942],
    'EL_Cases': [552, 890, 1470, 454, 1025, 5039, 2635, 2271, 1619, 1309, 1038, 738,
                 654, 564, 432, 411, 329, 269, 217, 194, 159, 211, 187, 146]
}

# UK DATA ARCHIVE SN4350 (1918-1919 INFLUENZA PANDEMIC MORTALITY)
SN4350_CONFIG = {
    'study_number': '4350',
    'doi': '10.5255/UKDA-SN-4350-1',
    'title': '1918-1919 Influenza Pandemic Mortality in England and Wales',
    'principal_investigator': 'Johnson, N.',
    'institution': 'University of Cambridge, Department of Geography',
    'date_published': '2001-07-31',
    'time_period_start': '1918-06-22',
    'time_period_end': '1919-05-10',
    'time_period_days': 46 * 7,  # approximately 46 weeks
    'n_administrative_units': 333,
    'spatial_coverage': 'England and Wales',
    'data_type': 'Weekly influenza mortality (deaths and death rates)',
    'expected_columns': ['week_ending', 'administrative_unit', 'deaths', 'death_rate']
}

# Influenza waves (from Registrar General's 1920 report)
INFLUENZA_WAVES = {
    'Wave 1': {
        'start': '1918-06-23',
        'end': '1918-09-14',
        'label': 'Summer 1918',
        'description': 'Initial wave in June-September 1918'
    },
    'Wave 2': {
        'start': '1918-09-15',
        'end': '1919-01-25',
        'label': 'Fall-Winter 1918-19',
        'description': 'Autumn/Winter pandemic peak September 1918 - January 1919'
    },
    'Wave 3': {
        'start': '1919-01-26',
        'end': '1919-05-10',
        'label': 'Winter-Spring 1919',
        'description': 'Spring wave January-May 1919'
    }
}

# ============================================================================
# ANALYSIS PARAMETERS
# ============================================================================

# Time series aggregation
AGGREGATION_UNIT = 'month'  # 'week', 'month', 'quarter', 'year'

# Cross-correlation analysis
CCF_CONFIG = {
    'max_lag_months': 260,  # ~5 years
    'max_lag_years': 260 / 12.0,
    'expected_post_infectious_lag_weeks': (2, 4),  # 2-4 weeks
    'expected_post_infectious_lag_months': (0.5, 1.0),  # ~0.5-1 month
}

# Granger causality test
GRANGER_CONFIG = {
    'max_lag': 12,  # months
    'alpha': 0.05,  # significance level
}

# Bayesian lag model
BAYESIAN_CONFIG = {
    'lag_hypothesis_months': [0, 2, 4, 8, 12, 26, 52, 104, 156, 208, 260],  # discrete lags to test
    'prior_type': 'uniform',  # 'uniform' or 'exponential'
}

# ============================================================================
# HYPOTHESIS DEFINITIONS
# ============================================================================

HYPOTHESES = {
    'H0_post_influenza_acute': {
        'name': 'Post-influenza autoimmune (acute)',
        'description': 'EL cases emerge 0-4 weeks after influenza peak',
        'expected_lag_weeks': (0, 4),
        'expected_peak_year': 1918,
        'plausibility': 'High if direct post-infectious mechanism'
    },
    'H0_post_influenza_subacute': {
        'name': 'Post-influenza autoimmune (subacute)',
        'description': 'EL cases emerge 4-12 weeks after influenza peak',
        'expected_lag_weeks': (4, 12),
        'expected_peak_year': 1918,
        'plausibility': 'Medium if delayed autoimmune response'
    },
    'H1_independent_pathogen': {
        'name': 'Independent pathogen (enterovirus, streptococcus)',
        'description': 'EL and influenza are unrelated; independent epidemic curves',
        'expected_lag_weeks': None,
        'expected_peak_year': 1924,
        'plausibility': 'High if independent etiology'
    },
    'H2_environmental_trigger': {
        'name': 'Environmental exposure with latency',
        'description': 'EL caused by environmental toxin/exposure with multi-year latency',
        'expected_lag_weeks': None,
        'expected_peak_year': 1924,
        'plausibility': 'Medium if environmental cause'
    },
    'H3_nosological_artifact': {
        'name': 'Nosological artifact / reporting bias',
        'description': 'EL is artifact of diagnostic criteria change or improved recognition',
        'expected_lag_weeks': None,
        'expected_peak_year': None,
        'plausibility': 'Low if robust case definitions applied'
    }
}

# ============================================================================
# STATISTICAL THRESHOLDS
# ============================================================================

SIGNIFICANCE_ALPHA = 0.05
CCF_SIGNIFICANCE_THRESHOLD = 0.3  # correlation coefficient
GRANGER_PVALUE_THRESHOLD = 0.05

# ============================================================================
# VISUALIZATION PARAMETERS
# ============================================================================

VIZ_CONFIG = {
    'figure_dpi': 300,
    'figure_format': 'png',
    'figure_style': 'seaborn-v0_8-darkgrid',
    'colors': {
        'influenza': '#1f77b4',  # steelblue
        'el': '#d62728',  # dark red
        'secondary': '#ff7f0e',  # orange
        'accent': '#2ca02c',  # green
        'neutral': '#7f7f7f'  # gray
    },
    'fonts': {
        'title': 14,
        'label': 12,
        'tick': 10,
        'legend': 11
    }
}

# ============================================================================
# REPORTING PARAMETERS
# ============================================================================

REPORT_CONFIG = {
    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'include_sections': [
        'executive_summary',
        'data_sources',
        'hypotheses',
        'methods',
        'results_temporal',
        'results_ccf',
        'results_granger',
        'interpretation',
        'conclusion',
        'next_steps'
    ]
}

# ============================================================================
# MOCK DATA GENERATION
# ============================================================================

MOCK_DATA_CONFIG = {
    'generate_mock_data': True,  # Set to False when using real SN4350 data
    'mock_influenza_seed': 42,
    'mock_flu_scale': 200,  # mean weekly deaths
    'mock_flu_noise': 50,  # standard deviation
}

# ============================================================================
# DEBUG & LOGGING
# ============================================================================

DEBUG = True
VERBOSE = True
LOG_LEVEL = 'INFO'  # 'DEBUG', 'INFO', 'WARNING', 'ERROR'

print(f"""
╔════════════════════════════════════════════════════════════════╗
║  EL TEMPORAL ANALYSIS - CONFIGURATION LOADED                  ║
╚════════════════════════════════════════════════════════════════╝
Project root:     {PROJECT_ROOT}
Data directory:   {DATA_DIR}
Output directory: {OUTPUT_DIR}
Results directory: {RESULTS_DIR}

UK Data Archive SN4350:
  - DOI: {SN4350_CONFIG['doi']}
  - Study: {SN4350_CONFIG['title']}
  - Status: WAITING FOR DOWNLOAD (3-day turnaround)

EL NOIDS data:
  - Years: {min(EL_KNOWN_DATA['Year'])}-{max(EL_KNOWN_DATA['Year'])}
  - Total cases: {sum(EL_KNOWN_DATA['EL_Cases'])}
  - Peak year: {EL_KNOWN_DATA['Year'][EL_KNOWN_DATA['EL_Cases'].index(max(EL_KNOWN_DATA['EL_Cases']))]}
  - Peak cases: {max(EL_KNOWN_DATA['EL_Cases'])}
  
Ready to proceed with Phase 1 analysis.
""")
