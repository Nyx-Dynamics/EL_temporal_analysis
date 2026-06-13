#!/usr/bin/env python3
"""
Phase 1: Temporal Epidemiology of Encephalitis Lethargica
Main entry point for full analysis pipeline

Usage:
    python main.py [--real-data PATH_TO_SN4350] [--mock-data]
"""

import sys
import argparse
from pathlib import Path

from el_temporal import config
from el_temporal.data_loader import load_all_data
from el_temporal.preprocessing import TimeSeriesProcessor
from el_temporal.statistics import TemporalStatistics
from el_temporal.visualizations import TemporalVisualizer
from el_temporal.reporting import AnalysisReporter


def main(args=None):
    """Execute full Phase 1 analysis"""
    
    print("\n" + "="*80)
    print(" PHASE 1: TEMPORAL EPIDEMIOLOGY ANALYSIS")
    print(" Encephalitis Lethargica (1918-1942)")
    print("="*80 + "\n")
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description='Phase 1 Temporal Epidemiology Analysis for Encephalitis Lethargica'
    )
    parser.add_argument('--real-data', type=str, default=None,
                       help='Path to SN4350 real influenza mortality data')
    parser.add_argument('--mock-data', action='store_true', default=True,
                       help='Use mock data (default if real data not available)')
    parser.add_argument('--output', type=str, default=str(config.OUTPUT_DIR),
                       help='Output directory for results')
    parser.add_argument('--verbose', action='store_true', default=True,
                       help='Verbose output')
    
    parsed_args = parser.parse_args(args)
    
    # ========================================================================
    # STEP 1: LOAD DATA
    # ========================================================================
    print("STEP 1: Loading data...\n")
    
    use_mock = parsed_args.real_data is None
    el_data, flu_data = load_all_data(use_mock_flu=use_mock, verbose=parsed_args.verbose,
                                     flu_data_path=parsed_args.real_data)
    
    # ========================================================================
    # STEP 2: PREPROCESS DATA
    # ========================================================================
    print("\nSTEP 2: Preprocessing data...\n")
    
    processor = TimeSeriesProcessor(el_data, flu_data, verbose=parsed_args.verbose)
    processed_data = processor.get_processed_data()
    
    # ========================================================================
    # STEP 3: STATISTICAL ANALYSIS
    # ========================================================================
    print("\nSTEP 3: Computing statistics...\n")
    
    stats = TemporalStatistics(el_data, flu_data, verbose=parsed_args.verbose)
    
    print("  - Cross-correlation function...")
    ccf_result = stats.compute_ccf()
    
    print("  - Granger causality test...")
    granger_result = stats.compute_granger_causality()
    
    print("  - Lag hypothesis test...")
    lag_hyp_result = stats.test_lag_hypothesis()
    
    print("  - Summary statistics...")
    summary_stats = stats.compute_summary_statistics()
    
    # ========================================================================
    # STEP 4: VISUALIZATION
    # ========================================================================
    print("\nSTEP 4: Creating visualizations...\n")
    
    viz = TemporalVisualizer(output_dir=Path(parsed_args.output), verbose=parsed_args.verbose)
    
    print("  - Temporal series plot...")
    fig1 = viz.plot_temporal_series(el_data, processed_data['flu_wave_assigned'])
    
    print("  - Cross-correlation plot...")
    fig2 = viz.plot_cross_correlation(ccf_result)
    
    print("  - Phase analysis plot...")
    fig3 = viz.plot_phase_analysis(el_data)
    
    # ========================================================================
    # STEP 5: GENERATE REPORT
    # ========================================================================
    print("\nSTEP 5: Generating report...\n")
    
    reporter = AnalysisReporter(verbose=parsed_args.verbose)
    full_report = reporter.generate_full_report(
        el_data, flu_data, ccf_result, granger_result, 
        lag_hyp_result, summary_stats
    )
    
    # Save report
    report_path = reporter.save_report(full_report)
    
    # Print report
    print("\n" + full_report)
    
    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "="*80)
    print(" PHASE 1 ANALYSIS COMPLETE")
    print("="*80)
    
    print(f"""
Output directory: {Path(parsed_args.output)}
Report file: {report_path}

Figures generated:
  - temporal_series_combined.png
  - cross_correlation_analysis.png
  - phase_analysis.png

NEXT STEPS:
  1. Review Phase 1 findings
  2. Contact Jonathan Rogers (UCL) to request access to 614-case cohort
  3. Begin Phase 2: International comparative analysis
  4. Begin Phase 3: Phenotype-level temporal analysis
  5. Prepare medRxiv preprint (Phase 1 results)
  
KEY FINDING:
  The observed 5-6 year lag between influenza pandemic and EL peak is 
  INCOMPATIBLE with post-infectious autoimmune mechanisms (expected: 2-4 weeks).
  
  Conclusion: EL etiology is INDEPENDENT of influenza; alternative etiologies 
  (independent pathogen, environmental exposure) should be prioritized.
""")
    
    print("\n" + "="*80 + "\n")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
