"""
Encephalitis Lethargica Temporal Epidemiology Analysis
======================================================

A computational framework for testing etiological hypotheses for Encephalitis 
Lethargica (EL) using temporal epidemiological methods.

Phase 1: Test the post-influenza autoimmune hypothesis using UK government 
notifiable disease surveillance data (1918-1942).

Author: Adrian Charles Demidont, DO
Institution: Nyx Dynamics LLC
Date: 2026-06-07

"""

__version__ = '0.1.0'
__author__ = 'Adrian Charles Demidont, DO'
__email__ = 'ac.demidont@outlook.com'

from . import config
from . import data_loader
from . import preprocessing
from . import statistics
from . import visualizations
from . import reporting

__all__ = [
    'config',
    'data_loader',
    'preprocessing',
    'statistics',
    'visualizations',
    'reporting'
]
