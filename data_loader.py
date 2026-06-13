"""
Data loading and validation for EL temporal analysis

Handles:
- UK Notifiable Diseases (NOIDS) annual data
- UK Data Archive SN4350 weekly influenza mortality
- Mock data generation for testing framework before SN4350 arrival
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
import warnings

from . import config

warnings.filterwarnings('ignore')


class DataLoader:
    """Load and validate EL and influenza datasets"""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
        self.el_data = None
        self.flu_data = None
        
    def load_el_noids(self, use_known_data=True):
        """
        Load Encephalitis Lethargica notification data from NOIDS
        
        Args:
            use_known_data (bool): Use pre-extracted EL case counts (verified)
            
        Returns:
            pd.DataFrame with columns ['Year', 'EL_Cases']
        """
        
        if use_known_data:
            # Use the manually verified EL case counts
            self.el_data = pd.DataFrame(config.EL_KNOWN_DATA)
            if self.verbose:
                print(f"✓ Loaded EL NOIDS data (pre-extracted): {len(self.el_data)} years")
                print(f"  Years: {self.el_data['Year'].min()}-{self.el_data['Year'].max()}")
                print(f"  Total cases: {self.el_data['EL_Cases'].sum():,}")
                print(f"  Peak: {self.el_data.loc[self.el_data['EL_Cases'].idxmax(), 'Year']:.0f} " 
                      f"({self.el_data['EL_Cases'].max():,} cases)")
            return self.el_data
        
        else:
            # Attempt to load from CSV if available
            el_csv = config.DATA_DIR / 'EL_NotifiedCases_1919-1942.csv'
            if el_csv.exists():
                self.el_data = pd.read_csv(el_csv)
                if self.verbose:
                    print(f"✓ Loaded EL data from {el_csv}")
                return self.el_data
            else:
                raise FileNotFoundError(
                    f"EL data file not found at {el_csv}\n"
                    f"Use use_known_data=True for pre-extracted data"
                )
    
    
    def load_flu_sn4350(self, filepath=None, use_mock=None):
        """
        Load UK Data Archive SN4350 weekly influenza mortality data
        
        Args:
            filepath (str): Path to SN4350 CSV/Excel file (if available)
            use_mock (bool): Generate mock data for testing. Default: auto-detect
            
        Returns:
            pd.DataFrame with columns ['week_ending', 'deaths', 'death_rate']
        """
        
        # Convert relative paths to absolute
        if filepath:
            filepath = str(Path(filepath).resolve())
        
        # Auto-detect if mock data should be used
        if use_mock is None:
            use_mock = filepath is None or not Path(filepath).exists()
        
        if use_mock:
            if self.verbose:
                print("⚠️  SN4350 real data not available. Generating mock data for testing...")
            self.flu_data = self._generate_mock_flu_data()
            if self.verbose:
                print(f"✓ Generated mock flu data: {len(self.flu_data)} weeks")
            return self.flu_data
        
        # Load real SN4350 data
        try:
            if filepath and (filepath.endswith('.xlsx') or filepath.endswith('.xls')):
                df = pd.read_excel(filepath)
            else:
                df = pd.read_csv(filepath)
            
            # Validate expected columns
            expected = config.SN4350_CONFIG['expected_columns']
            if not all(col in df.columns for col in expected):
                missing = [c for c in expected if c not in df.columns]
                raise ValueError(f"Missing expected columns: {missing}")
            
            # Ensure date column is datetime
            df['week_ending'] = pd.to_datetime(df['week_ending'])
            
            # Aggregate to nation-level (sum across 333 administrative units)
            self.flu_data = df.groupby('week_ending').agg({
                'deaths': 'sum',
                'death_rate': 'mean'
            }).reset_index()
            
            if self.verbose:
                print(f"✓ Loaded SN4350 data from {filepath}")
                print(f"  Weeks: {len(self.flu_data)}")
                print(f"  Date range: {self.flu_data['week_ending'].min()} to {self.flu_data['week_ending'].max()}")
                print(f"  Total deaths: {self.flu_data['deaths'].sum():,}")
            
            return self.flu_data
            
        except Exception as e:
            raise IOError(f"Failed to load SN4350 data: {str(e)}")
    
    
    def _generate_mock_flu_data(self):
        """
        Generate realistic mock influenza mortality data for testing
        
        Mimics the 3-wave pattern of the 1918-1919 pandemic:
        - Wave 1 (Jun-Sep 1918): moderate deaths
        - Wave 2 (Sep 1918-Jan 1919): peak deaths
        - Wave 3 (Jan-May 1919): declining deaths
        """
        
        np.random.seed(config.MOCK_DATA_CONFIG['mock_influenza_seed'])
        
        # Generate weekly dates
        start_date = pd.to_datetime(config.SN4350_CONFIG['time_period_start'])
        end_date = pd.to_datetime(config.SN4350_CONFIG['time_period_end'])
        dates = pd.date_range(start=start_date, end=end_date, freq='W')
        
        n_weeks = len(dates)
        
        # Create 3-wave pattern
        wave_pattern = np.zeros(n_weeks)
        
        for i, date in enumerate(dates):
            week_of_year = date.isocalendar()[1]
            month = date.month
            
            # Wave 1 (Jun-Sep): rising
            if month in [6, 7, 8, 9]:
                wave_pattern[i] = 0.4 + 0.3 * (month - 6) / 3
            
            # Wave 2 (Sep-Jan): peak in Dec-Jan
            elif month in [10, 11, 12, 1]:
                if month in [12, 1]:
                    wave_pattern[i] = 1.0  # Peak
                else:
                    wave_pattern[i] = 0.5 + 0.25 * (month - 9) / 2
            
            # Wave 3 (Jan-May): declining
            elif month in [2, 3, 4, 5]:
                wave_pattern[i] = 1.0 - 0.25 * (month - 1) / 4
        
        # Add realistic noise
        noise = np.random.normal(
            0, 
            config.MOCK_DATA_CONFIG['mock_flu_noise'], 
            n_weeks
        )
        
        # Calculate deaths
        base_deaths = config.MOCK_DATA_CONFIG['mock_flu_scale']
        deaths = (base_deaths * wave_pattern + noise).astype(int)
        deaths = np.maximum(deaths, 0)  # Ensure non-negative
        
        # Calculate death rates (per 1000 population)
        # Mock: assume ~36M population in England and Wales in 1918
        population = 36_000_000
        death_rates = (deaths / population) * 1000
        
        df = pd.DataFrame({
            'week_ending': dates,
            'deaths': deaths,
            'death_rate': death_rates
        })
        
        return df
    
    
    def get_el_data(self):
        """Return loaded EL data"""
        if self.el_data is None:
            raise ValueError("EL data not loaded. Call load_el_noids() first.")
        return self.el_data
    
    
    def get_flu_data(self):
        """Return loaded influenza data"""
        if self.flu_data is None:
            raise ValueError("Influenza data not loaded. Call load_flu_sn4350() first.")
        return self.flu_data
    
    
    def validate_data(self):
        """Validate loaded datasets"""
        
        if self.el_data is None or self.flu_data is None:
            raise ValueError("Both EL and influenza data must be loaded first")
        
        issues = []
        
        # Check EL data
        if self.el_data['EL_Cases'].isnull().any():
            issues.append("EL data contains NaN values")
        if (self.el_data['EL_Cases'] < 0).any():
            issues.append("EL data contains negative values")
        
        # Check flu data
        if self.flu_data['deaths'].isnull().any():
            issues.append("Influenza data contains NaN values")
        if (self.flu_data['deaths'] < 0).any():
            issues.append("Influenza data contains negative values")
        
        if issues:
            for issue in issues:
                print(f"⚠️  {issue}")
        else:
            if self.verbose:
                print("✓ Data validation passed")
        
        return len(issues) == 0


# ============================================================================
# CONVENIENCE FUNCTIONS
# ============================================================================

def load_all_data(use_mock_flu=True, verbose=True, flu_data_path=None):
    """
    Convenience function to load all required data
    
    Args:
        use_mock_flu (bool): Use mock flu data while waiting for SN4350
        verbose (bool): Print status messages
        flu_data_path (str): Path to real SN4350 data file (overrides use_mock_flu)
        
    Returns:
        tuple: (el_data, flu_data)
    """
    
    loader = DataLoader(verbose=verbose)
    el_data = loader.load_el_noids(use_known_data=True)
    
    # If real data path provided, use it; otherwise use mock/default
    if flu_data_path:
        flu_data = loader.load_flu_sn4350(filepath=flu_data_path, use_mock=False)
    else:
        flu_data = loader.load_flu_sn4350(use_mock=use_mock_flu)
    
    loader.validate_data()
    
    return el_data, flu_data


if __name__ == '__main__':
    # Test data loading
    print("\n" + "="*70)
    print("TESTING DATA LOADER")
    print("="*70 + "\n")
    
    loader = DataLoader(verbose=True)
    
    # Load EL data
    el = loader.load_el_noids()
    print(f"\nEL data shape: {el.shape}")
    print(f"EL data (first 5 rows):\n{el.head()}")
    
    # Load mock flu data (since real SN4350 isn't available yet)
    flu = loader.load_flu_sn4350(use_mock=True)
    print(f"\nFlu data shape: {flu.shape}")
    print(f"Flu data (first 5 rows):\n{flu.head()}")
    
    # Validate
    loader.validate_data()
    
    print("\n" + "="*70)
    print("DATA LOADER TEST COMPLETE")
    print("="*70 + "\n")
