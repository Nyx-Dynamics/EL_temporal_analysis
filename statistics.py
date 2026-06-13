"""
Statistical analysis for temporal epidemiology

Methods:
- Cross-correlation function (CCF) analysis
- Granger causality testing
- Bayesian lag hypothesis testing
"""

import numpy as np
import pandas as pd
from scipy import signal, stats
import warnings

from . import config

warnings.filterwarnings('ignore')


class TemporalStatistics:
    """Compute temporal epidemiological statistics"""
    
    def __init__(self, el_data, flu_data, verbose=True):
        """
        Initialize statistics calculator
        
        Args:
            el_data (pd.DataFrame): Annual EL cases
            flu_data (pd.DataFrame): Weekly flu deaths
            verbose (bool): Print status messages
        """
        self.el_data = el_data
        self.flu_data = flu_data
        self.verbose = verbose
    
    
    def compute_ccf(self, max_lag_months=None):
        """
        Compute cross-correlation function between flu and EL
        
        Tests: Does flu mortality at lag L predict EL cases?
        
        Args:
            max_lag_months (int): Maximum lag to test (default: from config)
            
        Returns:
            dict: {
                'lags': array of lags,
                'ccf': array of correlation coefficients,
                'peak_lag_months': lag with maximum correlation,
                'peak_lag_years': lag in years,
                'peak_correlation': maximum correlation coefficient,
                'lags_at_significance': lags with |r| > threshold
            }
        """
        
        if max_lag_months is None:
            max_lag_months = config.CCF_CONFIG['max_lag_months']
        
        # Create continuous monthly time series
        date_range = pd.date_range(
            start='1918-06-22',
            end='1942-12-31',
            freq='MS'  # month start
        )
        
        # Interpolate flu deaths to monthly
        flu_ts = pd.Series(index=date_range, dtype=float)
        flu_monthly = self.flu_data.copy()
        flu_monthly['year'] = flu_monthly['week_ending'].dt.year
        flu_monthly['month'] = flu_monthly['week_ending'].dt.month
        
        monthly_agg = flu_monthly.groupby([flu_monthly['week_ending'].dt.to_period('M')]).agg({
            'deaths': 'sum'
        }).reset_index()
        
        for _, row in monthly_agg.iterrows():
            period = row['week_ending']
            ts = pd.Timestamp(period.to_timestamp())
            flu_ts.loc[ts] = row['deaths']
        
        flu_ts = flu_ts.ffill().bfill()
        
        # Create EL time series
        el_ts = pd.Series(index=date_range, dtype=float)
        for _, row in self.el_data.iterrows():
            year = int(row['Year'])
            el_ts.loc[pd.Timestamp(year=year, month=1, day=1)] = row['EL_Cases']
        el_ts = el_ts.ffill().bfill()
        
        # Standardize
        flu_std = (flu_ts - flu_ts.mean()) / flu_ts.std()
        el_std = (el_ts - el_ts.mean()) / el_ts.std()
        
        # Convert to numpy arrays and ensure same length
        flu_array = flu_std.values
        el_array = el_std.values
        
        # Ensure arrays are same length
        min_len = min(len(flu_array), len(el_array))
        flu_array = flu_array[:min_len]
        el_array = el_array[:min_len]
        
        # Compute CCF at lags
        lags = np.arange(0, max_lag_months + 1)
        ccf_values = []
        
        for lag in lags:
            if lag == 0:
                # Simple correlation at zero lag
                valid_idx = ~(np.isnan(flu_array) | np.isnan(el_array))
                if np.sum(valid_idx) > 1:
                    ccf = np.corrcoef(flu_array[valid_idx], el_array[valid_idx])[0, 1]
                else:
                    ccf = np.nan
            else:
                # Lag flu relative to EL (does flu at time t predict EL at t+lag?)
                if lag < len(flu_array):
                    flu_lagged = flu_array[:-lag]
                    el_lagged = el_array[lag:]
                    valid_idx = ~(np.isnan(flu_lagged) | np.isnan(el_lagged))
                    if np.sum(valid_idx) > 1:
                        ccf = np.corrcoef(flu_lagged[valid_idx], el_lagged[valid_idx])[0, 1]
                    else:
                        ccf = np.nan
                else:
                    ccf = np.nan
            ccf_values.append(ccf)
        
        ccf_array = np.array(ccf_values)
        peak_idx = np.nanargmax(np.abs(ccf_array))
        peak_lag = lags[peak_idx]
        peak_corr = ccf_array[peak_idx]
        
        # Find lags at significance threshold
        threshold = config.CCF_SIGNIFICANCE_THRESHOLD
        sig_lags = lags[np.abs(ccf_array) > threshold]
        
        if self.verbose:
            print(f"✓ Computed cross-correlation function")
            print(f"  Peak lag: {peak_lag} months ({peak_lag/12:.1f} years)")
            print(f"  Peak correlation: {peak_corr:.4f}")
            print(f"  Significant lags (|r| > {threshold}): {len(sig_lags)}")
        
        return {
            'lags': lags,
            'ccf': ccf_array,
            'peak_lag_months': peak_lag,
            'peak_lag_years': peak_lag / 12.0,
            'peak_correlation': peak_corr,
            'lags_at_significance': sig_lags,
            'n_significant': len(sig_lags)
        }
    
    
    def compute_granger_causality(self, max_lag=None, alpha=None):
        """
        Granger causality test: does flu mortality Granger-cause EL?
        
        H0: Flu does NOT Granger-cause EL
        H1: Flu DOES Granger-cause EL
        
        Args:
            max_lag (int): Maximum lag to test (default: from config)
            alpha (float): Significance level (default: from config)
            
        Returns:
            dict: {
                'test_statistic': F-statistic,
                'p_value': p-value,
                'significant': whether H0 is rejected,
                'conclusion': Interpretation string
            }
        """
        
        if max_lag is None:
            max_lag = config.GRANGER_CONFIG['max_lag']
        if alpha is None:
            alpha = config.GRANGER_CONFIG['alpha']
        
        try:
            from statsmodels.tsa.stattools import grangercausalitytests
        except ImportError:
            if self.verbose:
                print("⚠️  statsmodels not installed. Skipping Granger causality test.")
            return None
        
        # Prepare data for Granger test
        date_range = pd.date_range(
            start='1918-06-22',
            end='1942-12-31',
            freq='MS'
        )
        
        # Monthly aggregation
        flu_ts = pd.Series(index=date_range, dtype=float)
        el_ts = pd.Series(index=date_range, dtype=float)
        
        flu_monthly = self.flu_data.copy()
        flu_monthly['period'] = flu_monthly['week_ending'].dt.to_period('M')
        monthly_agg = flu_monthly.groupby('period')['deaths'].sum().reset_index()
        
        for _, row in monthly_agg.iterrows():
            period = row['period']
            ts = pd.Timestamp(period.to_timestamp())
            if ts in flu_ts.index:
                flu_ts.loc[ts] = row['deaths']
        
        for _, row in self.el_data.iterrows():
            year = int(row['Year'])
            el_ts.loc[pd.Timestamp(year=year, month=1, day=1)] = row['EL_Cases']
        
        flu_ts = flu_ts.ffill().bfill()
        el_ts = el_ts.ffill().bfill()
        
        # Stack for Granger test
        data = pd.DataFrame({
            'EL': el_ts.values,
            'Flu': flu_ts.values
        })
        
        # Run test
        try:
            gc_result = grangercausalitytests(data, maxlag=max_lag, verbose=False)
            
            # Extract results from lag 1
            test_stat, p_value, _, _ = gc_result[1][0]
            significant = p_value < alpha
            
            conclusion = (
                "Flu mortality DOES Granger-cause EL (reject H0)"
                if significant
                else "No evidence that flu mortality Granger-causes EL (fail to reject H0)"
            )
            
            if self.verbose:
                print(f"✓ Computed Granger causality test")
                print(f"  Test statistic: {test_stat:.4f}")
                print(f"  P-value: {p_value:.4f}")
                print(f"  Significant (α={alpha}): {significant}")
                print(f"  Conclusion: {conclusion}")
            
            return {
                'test_statistic': test_stat,
                'p_value': p_value,
                'significant': significant,
                'alpha': alpha,
                'conclusion': conclusion
            }
        
        except Exception as e:
            if self.verbose:
                print(f"⚠️  Granger causality test failed: {str(e)}")
            return None
    
    
    def test_lag_hypothesis(self, expected_lag_weeks=None):
        """
        Test whether data is consistent with expected post-infectious lag
        
        Expected lag for post-influenza autoimmune: 2-4 weeks
        
        Args:
            expected_lag_weeks (tuple): (min, max) weeks expected for mechanism
            
        Returns:
            dict: {
                'expected_lag_months': converted to months,
                'observed_peak_lag': from CCF,
                'consistent': whether observed lag matches expected,
                'conclusion': Interpretation
            }
        """
        
        if expected_lag_weeks is None:
            expected_lag_weeks = config.CCF_CONFIG['expected_post_infectious_lag_weeks']
        
        # Get CCF result
        ccf_result = self.compute_ccf()
        observed_lag_months = ccf_result['peak_lag_months']
        observed_lag_years = ccf_result['peak_lag_years']
        
        # Convert expected lag to months
        expected_lag_min_months = expected_lag_weeks[0] / 4.33
        expected_lag_max_months = expected_lag_weeks[1] / 4.33
        
        # Check consistency
        consistent = (expected_lag_min_months <= observed_lag_months <= expected_lag_max_months)
        
        if consistent:
            conclusion = (
                f"✓ CONSISTENT: Observed lag ({observed_lag_months:.1f} months) falls within "
                f"expected range ({expected_lag_min_months:.1f}-{expected_lag_max_months:.1f} months)"
            )
        else:
            conclusion = (
                f"✗ INCONSISTENT: Observed lag ({observed_lag_months:.1f} months / {observed_lag_years:.1f} years) "
                f"is OUTSIDE expected range ({expected_lag_min_months:.1f}-{expected_lag_max_months:.1f} months) "
                f"for post-infectious mechanism"
            )
        
        if self.verbose:
            print(f"✓ Tested lag hypothesis")
            print(f"  Expected lag: {expected_lag_weeks[0]}-{expected_lag_weeks[1]} weeks "
                  f"({expected_lag_min_months:.1f}-{expected_lag_max_months:.1f} months)")
            print(f"  Observed lag: {observed_lag_months:.1f} months ({observed_lag_years:.1f} years)")
            print(f"  {conclusion}")
        
        return {
            'expected_lag_weeks': expected_lag_weeks,
            'expected_lag_months': (expected_lag_min_months, expected_lag_max_months),
            'observed_lag_months': observed_lag_months,
            'observed_lag_years': observed_lag_years,
            'consistent': consistent,
            'conclusion': conclusion
        }
    
    
    def compute_summary_statistics(self):
        """
        Compute summary statistics for both datasets
        
        Returns:
            dict: Summary statistics
        """
        
        stats_dict = {
            'EL': {
                'n_years': len(self.el_data),
                'years_range': f"{self.el_data['Year'].min()}-{self.el_data['Year'].max()}",
                'total_cases': self.el_data['EL_Cases'].sum(),
                'mean_cases_per_year': self.el_data['EL_Cases'].mean(),
                'median_cases_per_year': self.el_data['EL_Cases'].median(),
                'std_dev': self.el_data['EL_Cases'].std(),
                'peak_year': self.el_data.loc[self.el_data['EL_Cases'].idxmax(), 'Year'],
                'peak_cases': self.el_data['EL_Cases'].max(),
                'min_year': self.el_data.loc[self.el_data['EL_Cases'].idxmin(), 'Year'],
                'min_cases': self.el_data['EL_Cases'].min(),
            },
            'Influenza': {
                'n_weeks': len(self.flu_data),
                'date_range': f"{self.flu_data['week_ending'].min().date()} to {self.flu_data['week_ending'].max().date()}",
                'total_deaths': self.flu_data['deaths'].sum(),
                'mean_deaths_per_week': self.flu_data['deaths'].mean(),
                'median_deaths_per_week': self.flu_data['deaths'].median(),
                'std_dev': self.flu_data['deaths'].std(),
                'peak_week': self.flu_data.loc[self.flu_data['deaths'].idxmax(), 'week_ending'].date(),
                'peak_deaths': self.flu_data['deaths'].max(),
            }
        }
        
        if self.verbose:
            print(f"✓ Computed summary statistics")
        
        return stats_dict


def compute_all_statistics(el_data, flu_data, verbose=True):
    """
    Convenience function to compute all statistics
    
    Args:
        el_data (pd.DataFrame): Annual EL cases
        flu_data (pd.DataFrame): Weekly flu deaths
        verbose (bool): Print status messages
        
    Returns:
        dict: All statistical results
    """
    
    stats = TemporalStatistics(el_data, flu_data, verbose=verbose)
    
    return {
        'ccf': stats.compute_ccf(),
        'granger': stats.compute_granger_causality(),
        'lag_hypothesis': stats.test_lag_hypothesis(),
        'summary': stats.compute_summary_statistics()
    }


if __name__ == '__main__':
    # Test statistics
    from .data_loader import load_all_data
    
    print("\n" + "="*70)
    print("TESTING STATISTICAL ANALYSIS")
    print("="*70 + "\n")
    
    el, flu = load_all_data(verbose=True)
    
    stats = TemporalStatistics(el, flu, verbose=True)
    
    print("\n--- Summary Statistics ---")
    summary = stats.compute_summary_statistics()
    print(f"\nEL: {summary['EL']}")
    print(f"\nInfluenza: {summary['Influenza']}")
    
    print("\n--- Cross-Correlation Analysis ---")
    ccf = stats.compute_ccf()
    print(f"\nPeak lag: {ccf['peak_lag_months']} months ({ccf['peak_lag_years']:.1f} years)")
    print(f"Peak correlation: {ccf['peak_correlation']:.4f}")
    
    print("\n--- Lag Hypothesis Test ---")
    hyp = stats.test_lag_hypothesis()
    print(f"\n{hyp['conclusion']}")
    
    print("\n" + "="*70)
    print("STATISTICAL ANALYSIS TEST COMPLETE")
    print("="*70 + "\n")
