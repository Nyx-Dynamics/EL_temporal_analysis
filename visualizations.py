"""
Visualization module for temporal epidemiology analysis

Generates publication-quality figures for:
- Time series (EL vs influenza)
- Cross-correlation function
- Phase analysis
- Temporal relationship diagrams
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import seaborn as sns
import warnings

from . import config

warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = config.VIZ_CONFIG['figure_dpi']
plt.rcParams['font.size'] = config.VIZ_CONFIG['fonts']['label']


class TemporalVisualizer:
    """Create publication-quality visualizations"""
    
    def __init__(self, output_dir=config.OUTPUT_DIR, verbose=True):
        self.output_dir = output_dir
        self.verbose = verbose
        self.figures = []
    
    
    def plot_temporal_series(self, el_data, flu_monthly_data, save=True):
        """
        Create main temporal series figure showing EL vs influenza
        
        Args:
            el_data (pd.DataFrame): Annual EL cases
            flu_monthly_data (pd.DataFrame): Monthly flu deaths (with wave assignments)
            save (bool): Save figure
            
        Returns:
            matplotlib.figure.Figure
        """
        
        fig, axes = plt.subplots(3, 1, figsize=(14, 10))
        
        # ====== Panel A: Influenza weekly/monthly deaths ======
        ax1 = axes[0]
        
        if 'wave' in flu_monthly_data.columns:
            flu_sorted = flu_monthly_data.sort_values('month')
            
            for wave in flu_sorted['wave'].unique():
                subset = flu_sorted[flu_sorted['wave'] == wave]
                ax1.bar(range(len(subset)), subset['deaths'].values, 
                       label=wave, alpha=0.8, width=0.8)
        else:
            ax1.bar(range(len(flu_monthly_data)), flu_monthly_data['deaths'].values, 
                   color=config.VIZ_CONFIG['colors']['influenza'], alpha=0.7)
        
        ax1.set_ylabel('Deaths per month', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax1.set_title('Panel A: Influenza Pandemic Mortality (1918-1919)', 
                     fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax1.grid(axis='y', alpha=0.3)
        ax1.legend(loc='upper right', fontsize=config.VIZ_CONFIG['fonts']['legend'])
        ax1.set_xticks([])
        
        # ====== Panel B: EL annual cases ======
        ax2 = axes[1]
        
        colors = [config.VIZ_CONFIG['colors']['el'] if year != 1924 
                 else config.VIZ_CONFIG['colors']['secondary'] 
                 for year in el_data['Year']]
        
        ax2.bar(el_data['Year'], el_data['EL_Cases'], color=colors, alpha=0.8, width=0.8)
        ax2.axvline(x=1918, color=config.VIZ_CONFIG['colors']['influenza'], 
                   linestyle='--', linewidth=2.5, label='Influenza peak (Aug 1918)')
        ax2.axvline(x=1924, color=config.VIZ_CONFIG['colors']['secondary'], 
                   linestyle='--', linewidth=2.5, label='EL peak (1924)', alpha=0.8)
        
        ax2.set_ylabel('Cases per year', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax2.set_title('Panel B: Encephalitis Lethargica Notifications (1919-1942)', 
                     fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        ax2.legend(loc='upper right', fontsize=config.VIZ_CONFIG['fonts']['legend'])
        ax2.set_xlabel('Year', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        
        # ====== Panel C: Temporal relationship ======
        ax3 = axes[2]
        
        ax3.bar(el_data['Year'], el_data['EL_Cases'], 
               color=config.VIZ_CONFIG['colors']['el'], alpha=0.7, label='EL cases', width=0.8)
        ax3.axvline(x=1918, color=config.VIZ_CONFIG['colors']['influenza'], 
                   linestyle='--', linewidth=2.5, alpha=0.7)
        ax3.axvline(x=1924, color=config.VIZ_CONFIG['colors']['secondary'], 
                   linestyle='--', linewidth=2.5, alpha=0.8)
        
        # Lag annotation
        ax3.annotate('', xy=(1924, 3000), xytext=(1918, 3000),
                    arrowprops=dict(arrowstyle='<->', color='black', lw=2.5))
        ax3.text(1921, 2500, '5-6 year lag\n(incompatible with\npost-infectious\nmechanism)',
                ha='center', fontsize=config.VIZ_CONFIG['fonts']['legend'], 
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7, edgecolor='black', linewidth=1.5))
        
        ax3.set_ylabel('EL Cases', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax3.set_xlabel('Year', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax3.set_title('Panel C: Temporal Mismatch Between Influenza and EL', 
                     fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax3.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        if save:
            filename = self.output_dir / 'temporal_series_combined.png'
            plt.savefig(filename, dpi=config.VIZ_CONFIG['figure_dpi'], bbox_inches='tight')
            if self.verbose:
                print(f"✓ Saved: {filename}")
        
        self.figures.append(fig)
        return fig
    
    
    def plot_cross_correlation(self, ccf_result, save=True):
        """
        Create cross-correlation function visualization
        
        Args:
            ccf_result (dict): Results from compute_ccf()
            save (bool): Save figure
            
        Returns:
            matplotlib.figure.Figure
        """
        
        fig, axes = plt.subplots(2, 1, figsize=(13, 9))
        
        lags = ccf_result['lags']
        ccf = ccf_result['ccf']
        peak_lag = ccf_result['peak_lag_months']
        peak_corr = ccf_result['peak_correlation']
        
        # ====== Panel A: Full lag range ======
        ax1 = axes[0]
        
        ax1.stem(lags, ccf, basefmt=' ', linefmt=f'C0-', markerfmt='C0o')
        ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
        ax1.axvline(x=peak_lag, color=config.VIZ_CONFIG['colors']['secondary'], 
                   linestyle='--', linewidth=2.5, label=f'Peak lag: {peak_lag} months ({peak_lag/12:.1f} years)')
        ax1.axhline(y=config.CCF_SIGNIFICANCE_THRESHOLD, color='red', linestyle=':', 
                   linewidth=1.5, alpha=0.7, label=f'Significance threshold (|r|={config.CCF_SIGNIFICANCE_THRESHOLD})')
        ax1.axhline(y=-config.CCF_SIGNIFICANCE_THRESHOLD, color='red', linestyle=':', 
                   linewidth=1.5, alpha=0.7)
        
        ax1.set_ylabel('Cross-correlation coefficient', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax1.set_title(f'Panel A: Cross-Correlation Function (0-260 months)\nPeak: r={peak_corr:.3f} at {peak_lag/12:.1f}-year lag', 
                     fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax1.grid(alpha=0.3)
        ax1.legend(fontsize=config.VIZ_CONFIG['fonts']['legend'])
        ax1.set_xlim([0, 260])
        
        # ====== Panel B: Early lags (0-12 months) ======
        ax2 = axes[1]
        
        early_idx = lags <= 12
        early_lags = lags[early_idx]
        early_ccf = ccf[early_idx]
        
        ax2.stem(early_lags, early_ccf, basefmt=' ', linefmt='C0-', markerfmt='C0o')
        ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
        ax2.fill_between([0, 1], -1, 1, alpha=0.15, color='green', 
                        label='Expected post-infectious\nlag window (2-4 weeks ≈ 0.5-1 month)')
        ax2.axhline(y=config.CCF_SIGNIFICANCE_THRESHOLD, color='red', linestyle=':', 
                   linewidth=1.5, alpha=0.7)
        ax2.axhline(y=-config.CCF_SIGNIFICANCE_THRESHOLD, color='red', linestyle=':', 
                   linewidth=1.5, alpha=0.7)
        
        ax2.set_ylabel('Cross-correlation coefficient', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax2.set_xlabel('Lag (months)', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax2.set_title('Panel B: Early Lag Detail (0-12 months)\nNo significant correlation in post-infectious window', 
                     fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax2.grid(alpha=0.3)
        ax2.legend(fontsize=config.VIZ_CONFIG['fonts']['legend'], loc='upper right')
        ax2.set_xlim([0, 12])
        ax2.set_ylim([-1, 1])
        
        plt.tight_layout()
        
        if save:
            filename = self.output_dir / 'cross_correlation_analysis.png'
            plt.savefig(filename, dpi=config.VIZ_CONFIG['figure_dpi'], bbox_inches='tight')
            if self.verbose:
                print(f"✓ Saved: {filename}")
        
        self.figures.append(fig)
        return fig
    
    
    def plot_phase_analysis(self, el_data, save=True):
        """
        Create phase decomposition visualization
        
        Args:
            el_data (pd.DataFrame): Annual EL cases
            save (bool): Save figure
            
        Returns:
            matplotlib.figure.Figure
        """
        
        fig, ax = plt.subplots(figsize=(13, 7))
        
        # Define phases
        phase1 = el_data[(el_data['Year'] >= 1919) & (el_data['Year'] <= 1921)]
        phase2 = el_data[(el_data['Year'] >= 1922) & (el_data['Year'] <= 1924)]
        phase3 = el_data[(el_data['Year'] >= 1925) & (el_data['Year'] <= 1942)]
        
        # Plot with phase colors
        ax.bar(phase1['Year'], phase1['EL_Cases'], label='Phase 1: Emergence (1919-1921)', 
              color=config.VIZ_CONFIG['colors']['influenza'], alpha=0.7, width=0.8)
        ax.bar(phase2['Year'], phase2['EL_Cases'], label='Phase 2: Rapid Rise (1922-1924)', 
              color=config.VIZ_CONFIG['colors']['secondary'], alpha=0.8, width=0.8)
        ax.bar(phase3['Year'], phase3['EL_Cases'], label='Phase 3: Decline (1925-1942)', 
              color=config.VIZ_CONFIG['colors']['el'], alpha=0.7, width=0.8)
        
        # Phase lines
        ax.axvline(x=1921.5, color='black', linestyle='--', linewidth=1.5, alpha=0.5)
        ax.axvline(x=1924.5, color='black', linestyle='--', linewidth=1.5, alpha=0.5)
        
        # Annotations
        phase1_mean = phase1['EL_Cases'].mean()
        phase2_mean = phase2['EL_Cases'].mean()
        phase3_mean = phase3['EL_Cases'].mean()
        
        ax.text(1920, 4500, f'Phase 1 Mean:\n{phase1_mean:.0f} cases/yr', 
               ha='center', fontsize=config.VIZ_CONFIG['fonts']['legend'], 
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        ax.text(1923, 4500, f'Phase 2 Mean:\n{phase2_mean:.0f} cases/yr', 
               ha='center', fontsize=config.VIZ_CONFIG['fonts']['legend'],
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        ax.text(1933, 4500, f'Phase 3 Mean:\n{phase3_mean:.0f} cases/yr', 
               ha='center', fontsize=config.VIZ_CONFIG['fonts']['legend'],
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        ax.set_ylabel('EL Cases per year', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax.set_xlabel('Year', fontsize=config.VIZ_CONFIG['fonts']['label'], fontweight='bold')
        ax.set_title('Phase Decomposition: EL Epidemic Dynamics',
                    fontsize=config.VIZ_CONFIG['fonts']['title'], fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        ax.legend(fontsize=config.VIZ_CONFIG['fonts']['legend'], loc='upper right')
        
        plt.tight_layout()
        
        if save:
            filename = self.output_dir / 'phase_analysis.png'
            plt.savefig(filename, dpi=config.VIZ_CONFIG['figure_dpi'], bbox_inches='tight')
            if self.verbose:
                print(f"✓ Saved: {filename}")
        
        self.figures.append(fig)
        return fig


if __name__ == '__main__':
    # Test visualizations
    from .data_loader import load_all_data
    from .preprocessing import TimeSeriesProcessor
    from .statistics import TemporalStatistics
    
    print("\n" + "="*70)
    print("TESTING VISUALIZATIONS")
    print("="*70 + "\n")
    
    el, flu = load_all_data(verbose=True)
    
    processor = TimeSeriesProcessor(el, flu, verbose=False)
    processed = processor.get_processed_data()
    
    stats = TemporalStatistics(el, flu, verbose=False)
    ccf = stats.compute_ccf()
    
    viz = TemporalVisualizer(verbose=True)
    
    print("\nGenerating figures...")
    fig1 = viz.plot_temporal_series(el, processed['flu_wave_assigned'])
    fig2 = viz.plot_cross_correlation(ccf)
    fig3 = viz.plot_phase_analysis(el)
    
    print("\n" + "="*70)
    print("VISUALIZATION TEST COMPLETE")
    print("="*70 + "\n")
