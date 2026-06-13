"""
Data preprocessing and time series alignment

Handles:
- Temporal alignment of EL (annual) and influenza (weekly) data
- Time series aggregation (monthly, quarterly, annual)
- Flu wave assignment
- Time series standardization for statistical analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime

from . import config


class TimeSeriesProcessor:
    """Preprocess and align temporal data for analysis"""
    
    def __init__(self, el_data, flu_data, verbose=True):
        """
        Initialize processor with EL and influenza datasets
        
        Args:
            el_data (pd.DataFrame): Annual EL cases ['Year', 'EL_Cases']
            flu_data (pd.DataFrame): Weekly flu deaths ['week_ending', 'deaths', 'death_rate']
            verbose (bool): Print status messages
        """
        self.el_data = el_data.copy()
        self.flu_data = flu_data.copy()
        self.verbose = verbose
        
        # Ensure proper data types
        self.el_data['Year'] = self.el_data['Year'].astype(int)
        self.el_data['EL_Cases'] = self.el_data['EL_Cases'].astype(int)
        self.flu_data['week_ending'] = pd.to_datetime(self.flu_data['week_ending'])
        self.flu_data['deaths'] = self.flu_data['deaths'].astype(int)
        self.flu_data['death_rate'] = self.flu_data['death_rate'].astype(float)
        
        self.flu_monthly = None
        self.flu_quarterly = None
        self.flu_annual = None
        self.flu_wave_assigned = None
    
    
    def aggregate_flu_to_monthly(self):
        """
        Aggregate weekly flu deaths to monthly totals
        
        Returns:
            pd.DataFrame with columns ['month', 'deaths', 'death_rate', 'year', 'month_num']
        """
        
        df = self.flu_data.copy()
        df['year'] = df['week_ending'].dt.year
        df['month'] = df['week_ending'].dt.to_period('M')
        df['year_month'] = df['week_ending'].dt.to_period('M').astype(str)
        
        monthly = df.groupby('month').agg({
            'deaths': 'sum',
            'death_rate': 'mean',
            'year': 'first'
        }).reset_index()
        
        monthly['month_num'] = monthly['month'].dt.month
        monthly = monthly.sort_values('month').reset_index(drop=True)
        
        self.flu_monthly = monthly
        
        if self.verbose:
            print(f"✓ Aggregated to monthly: {len(monthly)} months")
        
        return monthly
    
    
    def aggregate_flu_to_quarterly(self):
        """
        Aggregate weekly flu deaths to quarterly totals
        
        Returns:
            pd.DataFrame with columns ['quarter', 'deaths', 'death_rate', 'year']
        """
        
        df = self.flu_data.copy()
        df['year'] = df['week_ending'].dt.year
        df['quarter'] = df['week_ending'].dt.to_period('Q')
        
        quarterly = df.groupby('quarter').agg({
            'deaths': 'sum',
            'death_rate': 'mean',
            'year': 'first'
        }).reset_index()
        
        quarterly = quarterly.sort_values('quarter').reset_index(drop=True)
        
        self.flu_quarterly = quarterly
        
        if self.verbose:
            print(f"✓ Aggregated to quarterly: {len(quarterly)} quarters")
        
        return quarterly
    
    
    def aggregate_flu_to_annual(self):
        """
        Aggregate weekly flu deaths to annual totals
        
        Returns:
            pd.DataFrame with columns ['year', 'deaths', 'death_rate']
        """
        
        df = self.flu_data.copy()
        df['year'] = df['week_ending'].dt.year
        
        annual = df.groupby('year').agg({
            'deaths': 'sum',
            'death_rate': 'mean'
        }).reset_index()
        
        annual = annual.sort_values('year').reset_index(drop=True)
        
        self.flu_annual = annual
        
        if self.verbose:
            print(f"✓ Aggregated to annual: {len(annual)} years")
        
        return annual
    
    
    def assign_flu_waves(self):
        """
        Assign flu wave labels based on temporal windows
        
        Returns:
            pd.DataFrame: Monthly flu data with 'wave' column
        """
        
        if self.flu_monthly is None:
            self.aggregate_flu_to_monthly()
        
        df = self.flu_monthly.copy()
        
        # Initialize wave column
        df['wave'] = 'Other'
        
        # Extract month and year for wave assignment
        df['month_start'] = df['month'].dt.start_time
        
        # Wave 1: Jun 23 - Sep 14, 1918
        wave1_start = pd.Timestamp('1918-06-23')
        wave1_end = pd.Timestamp('1918-09-14')
        df.loc[
            (df['month_start'] >= wave1_start) & (df['month_start'] <= wave1_end),
            'wave'
        ] = 'Wave 1 (Summer 1918)'
        
        # Wave 2: Sep 15, 1918 - Jan 25, 1919
        wave2_start = pd.Timestamp('1918-09-15')
        wave2_end = pd.Timestamp('1919-01-25')
        df.loc[
            (df['month_start'] >= wave2_start) & (df['month_start'] <= wave2_end),
            'wave'
        ] = 'Wave 2 (Fall-Winter 1918-19)'
        
        # Wave 3: Jan 26 - May 10, 1919
        wave3_start = pd.Timestamp('1919-01-26')
        wave3_end = pd.Timestamp('1919-05-10')
        df.loc[
            (df['month_start'] >= wave3_start) & (df['month_start'] <= wave3_end),
            'wave'
        ] = 'Wave 3 (Winter-Spring 1919)'
        
        self.flu_wave_assigned = df
        
        if self.verbose:
            print(f"✓ Assigned flu waves")
            for wave in df['wave'].unique():
                n = (df['wave'] == wave).sum()
                print(f"  {wave}: {n} months")
        
        return df
    
    
    def get_processed_data(self):
        """
        Get all processed datasets
        
        Returns:
            dict: {'el_annual', 'flu_weekly', 'flu_monthly', 'flu_quarterly', 'flu_annual', 'flu_wave_assigned'}
        """
        
        if self.flu_monthly is None:
            self.aggregate_flu_to_monthly()
        if self.flu_quarterly is None:
            self.aggregate_flu_to_quarterly()
        if self.flu_annual is None:
            self.aggregate_flu_to_annual()
        if self.flu_wave_assigned is None:
            self.assign_flu_waves()
        
        return {
            'el_annual': self.el_data,
            'flu_weekly': self.flu_data,
            'flu_monthly': self.flu_monthly,
            'flu_quarterly': self.flu_quarterly,
            'flu_annual': self.flu_annual,
            'flu_wave_assigned': self.flu_wave_assigned
        }
    
    
    def standardize_series(self, series):
        """
        Standardize a time series (z-score)
        
        Args:
            series (pd.Series or np.array): Time series data
            
        Returns:
            np.array: Standardized series (mean=0, std=1)
        """
        
        mean = np.mean(series)
        std = np.std(series)
        
        if std == 0:
            return np.zeros_like(series)
        
        return (series - mean) / std
    
    
    def create_aligned_timeseries(self, unit='month'):
        """
        Create aligned time series at specified temporal resolution
        
        Args:
            unit (str): 'week', 'month', 'quarter', or 'year'
            
        Returns:
            pd.DataFrame: Aligned time series with EL and flu data
        """
        
        if unit == 'month':
            if self.flu_monthly is None:
                self.aggregate_flu_to_monthly()
            
            # Create date index
            dates = self.flu_monthly['month'].astype(str)
            aligned = self.flu_monthly[['month', 'deaths', 'death_rate']].copy()
            aligned.columns = ['period', 'flu_deaths', 'flu_death_rate']
            
        elif unit == 'year':
            if self.flu_annual is None:
                self.aggregate_flu_to_annual()
            
            dates = self.flu_annual['year']
            aligned = self.flu_annual[['year', 'deaths', 'death_rate']].copy()
            aligned.columns = ['period', 'flu_deaths', 'flu_death_rate']
        
        elif unit == 'quarter':
            if self.flu_quarterly is None:
                self.aggregate_flu_to_quarterly()
            
            dates = self.flu_quarterly['quarter'].astype(str)
            aligned = self.flu_quarterly[['quarter', 'deaths', 'death_rate']].copy()
            aligned.columns = ['period', 'flu_deaths', 'flu_death_rate']
        
        else:
            raise ValueError(f"Unknown unit: {unit}")
        
        if self.verbose:
            print(f"✓ Created aligned time series (unit={unit}): {len(aligned)} periods")
        
        return aligned


def process_all_data(el_data, flu_data, verbose=True):
    """
    Convenience function to process all data
    
    Args:
        el_data (pd.DataFrame): Annual EL cases
        flu_data (pd.DataFrame): Weekly flu deaths
        verbose (bool): Print status messages
        
    Returns:
        dict: Processed datasets
    """
    
    processor = TimeSeriesProcessor(el_data, flu_data, verbose=verbose)
    return processor.get_processed_data()


if __name__ == '__main__':
    # Test preprocessing
    from .data_loader import load_all_data
    
    print("\n" + "="*70)
    print("TESTING DATA PREPROCESSING")
    print("="*70 + "\n")
    
    el, flu = load_all_data(verbose=True)
    
    processor = TimeSeriesProcessor(el, flu, verbose=True)
    monthly = processor.aggregate_flu_to_monthly()
    quarterly = processor.aggregate_flu_to_quarterly()
    annual = processor.aggregate_flu_to_annual()
    waves = processor.assign_flu_waves()
    
    print(f"\nMonthly flu data:\n{monthly.head()}")
    print(f"\nAnnual flu data:\n{annual.head()}")
    print(f"\nWave-assigned data:\n{waves.head()}")
    
    print("\n" + "="*70)
    print("DATA PREPROCESSING TEST COMPLETE")
    print("="*70 + "\n")
