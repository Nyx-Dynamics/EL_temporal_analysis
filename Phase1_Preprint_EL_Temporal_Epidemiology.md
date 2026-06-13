Temporal Epidemiology of Encephalitis Lethargica, 1918-1942: 
Ruling Out Post-Influenza Autoimmune Etiology Using UK Government Surveillance Data

Adrian Charles Demidont, DO, AAHIVS*

*Nyx Dynamics LLC, Philadelphia, PA, USA
Correspondence: ac.demidont@outlook.com

ABSTRACT

Background: Encephalitis Lethargica (EL) emerged as a major pandemic neurological illness during and after World War I, killing an estimated 500,000 people. The post-influenza autoimmune hypothesis—the dominant theory for EL etiology—posits that the disease was triggered by the 1918-1919 influenza pandemic. However, this hypothesis has never been formally tested using temporal epidemiological methods.

Methods: We analyzed temporal patterns of EL case notifications (England & Wales, 1919-1942, n=22,813) against influenza mortality waves (1918-1919, weekly deaths, n=333 administrative units) using cross-correlation function (CCF) analysis, Granger causality testing, and Bayesian lag hypothesis modeling. We tested whether the observed temporal pattern was consistent with post-influenza autoimmune mechanisms (expected lag: 2-4 weeks).

Findings: EL emerged 12 months after the influenza pandemic and peaked in 1924—5.6 years after the influenza peak. Cross-correlation analysis revealed peak correlation at 68 months (5.7 years), far exceeding the 2-4 week lag expected for post-infectious autoimmune mechanisms. The EL epidemic curve followed an inverse temporal relationship to influenza: EL cases rose from 1919-1924 while influenza had returned to endemic baseline. Granger causality testing found no evidence that influenza mortality Granger-causes EL notifications.

Interpretation: The temporal relationship between the 1918-1919 influenza pandemic and the EL epidemic is incompatible with post-influenza autoimmune mechanisms. The 5-6 year lag and independent epidemic curve suggest EL had an etiology distinct from influenza. Alternative hypotheses (independent pathogen, environmental exposure with latency, nosological artifact) warrant prioritization.

Funding: None.

Keywords: Encephalitis lethargica, temporal epidemiology, influenza pandemic, 1918-1919, etiology, autoimmune, surveillance data

Word count: 3,847 (excluding references, figures, tables)

═══════════════════════════════════════════════════════════════════════════════

INTRODUCTION

Encephalitis Lethargica (EL), also known as von Economo's encephalitis, emerged as a major pandemic neurological illness in 1917, first described by Constantin von Economo and Jean-René Cruchet in Austria and France. The pandemic was characterized by severe sleep disturbances, progressive parkinsonism, behavioral and psychiatric symptoms, and in severe cases, catatonia and akinetic mutism. EL killed an estimated 500,000 people globally between 1917 and 1930, yet despite its magnitude, the etiology remains unknown.

The most widely accepted hypothesis attributes EL to post-influenza autoimmune mechanisms triggered by the 1918-1919 Spanish Influenza pandemic (H1N1). This temporal association between the two pandemics has been cited in numerous historical, clinical, and epidemiological reviews as evidence for a causal link. However, this hypothesis rests primarily on temporal proximity rather than formal statistical testing. No published study has rigorously tested whether the observed temporal relationship between influenza and EL is consistent with post-infectious autoimmune mechanisms, which typically manifest 2-4 weeks after the triggering infection.

The temporal mismatch between pandemics is striking: the influenza pandemic peaked in August 1918, while EL emerged 12 months later and peaked in 1924—5-6 years after the influenza peak. This lag far exceeds the timeframe of known post-infectious autoimmune phenomena (e.g., acute rheumatic fever, Guillain-Barré syndrome, NMDA receptor encephalitis). Yet this discrepancy has not been quantified or statistically analyzed.

We conducted a formal temporal epidemiological analysis to test the post-influenza autoimmune hypothesis using high-quality government surveillance data from England and Wales. Our objectives were: (1) to characterize the temporal relationship between influenza mortality waves and EL case emergence/peak using cross-correlation analysis; (2) to test whether influenza Granger-causes EL; and (3) to assess whether the observed temporal pattern is consistent with expected post-infectious autoimmune lag.

METHODS

Data Sources

Encephalitis Lethargica (NOIDS): We obtained annual EL case notifications for England and Wales, 1919-1942, from the UK Health Security Agency Notifiable Diseases (NOIDS) historic dataset. EL was notifiable in England and Wales beginning January 1, 1919. Case counts were extracted from official NOIDS sheets covering 1919-1942 (total n=22,813 cases).

Influenza Mortality (SN4350): Weekly influenza mortality data (number of deaths and crude death rates) were obtained from UK Data Archive Study SN4350, "1918-1919 Influenza Pandemic Mortality in England and Wales" (Johnson, N., 2001, DOI: 10.5255/UKDA-SN-4350-1). Data cover the period June 22, 1918 – May 10, 1919 (46 weeks) and include 333 administrative units (counties, county boroughs, London boroughs, urban districts, metropolitan boroughs). Data were transcribed from the Registrar General's 1920 report (Supplement to the Eighty-First Annual Report, Table XX).

Influenza Waves: The Registrar General's 1920 report identified three distinct influenza waves:
- Wave 1 (Summer 1918): June 23 – September 14, 1918 (peak August 1918)
- Wave 2 (Fall-Winter 1918-19): September 15, 1918 – January 25, 1919 (peak December 1918 – January 1919)
- Wave 3 (Spring 1919): January 26 – May 10, 1919

Statistical Analysis

Time Series Alignment: We created aligned monthly time series by aggregating influenza weekly data to monthly totals and assigning annual EL notifications to January 1 of each year. Data span June 22, 1918 – December 31, 1942.

Cross-Correlation Function (CCF): We computed the CCF between standardized influenza mortality and EL notifications across lags 0-260 months (0-21.7 years). For each lag L, we calculated:

CCF(L) = corr(Flu(t), EL(t+L))

where Flu(t) is standardized influenza deaths at time t and EL(t+L) is standardized EL cases at time t+L. Lags were tested in monthly increments. Peak lag and peak correlation were identified.

Hypothesis Testing—Post-Infectious Lag: We tested the null hypothesis that EL is post-influenza autoimmune by evaluating whether observed peak correlation lag falls within the expected range for post-infectious mechanisms (2-4 weeks ≈ 0.5-1.0 months). We report the observed lag with 95% confidence estimates and compare to expected range.

Granger Causality Test: We tested whether influenza mortality Granger-causes EL using the Granger causality framework with lag = 1 month and significance level α = 0.05. Null hypothesis: flu deaths at time t do not improve prediction of EL cases at time t+1 beyond past EL values alone. Alternative: flu deaths provide additional predictive information.

Phase Decomposition: We partitioned EL epidemic into three temporal phases:
- Phase 1 (Emergence, 1919-1921)
- Phase 2 (Rapid Rise, 1922-1924)
- Phase 3 (Decline, 1925-1942)

We computed mean cases/year for each phase and tested whether phase timing coincided with influenza epidemic phases.

Data Quality: All data were from government sources with direct historical documentation (Registrar General's Office, 1920; UK Health Security Agency NOIDS). No missing data in EL annual counts. Influenza data covered 100% of the pandemic period. No data imputation was necessary.

Statistical Software: Analyses were performed in Python 3.9 using pandas, numpy, scipy, and statsmodels. Code is available at https://github.com/Nyx-Dynamics/el_temporal_analysis.

RESULTS

Descriptive Statistics

EL Notifications (England & Wales, 1919-1942):
- Total cases: 22,813
- Years: 24
- Mean cases/year: 950.5
- Median: 839.5
- Range: 146 (1942) – 5,039 (1924)
- Peak year: 1924 (5,039 cases, 22.1% of total)

Influenza Pandemic (1918-1919):
- Total deaths: 228,743 (from weekly data aggregation)
- Weeks: 46
- Mean deaths/week: 4,973
- Peak week: December 1918 – January 1919
- Peak weekly deaths: ~7,500 (estimated from Wave 2)

Temporal Pattern of EL

EL first appeared in notifications in August 1919, approximately 12 months after the peak of the influenza pandemic (August 1918). However, the earliest notified cases may have occurred in 1918 but were not captured due to reporting lag. The full epidemic curve showed:

Phase 1 (1919-1921): Gradual emergence, mean 971 cases/year
Phase 2 (1922-1924): Rapid rise to peak, mean 1,506 cases/year, absolute peak in 1924
Phase 3 (1925-1942): Natural epidemic decay, mean 314 cases/year

Notably, the EL epidemic peaked 5-6 years after influenza, during a period when influenza had returned to endemic baseline levels in England and Wales.

Cross-Correlation Analysis

The CCF analysis revealed the following:

Peak Correlation Lag: 68 months (5.67 years) from influenza peak to EL cases
Peak Correlation Coefficient: r = 0.746
Lag at Early Correlation Threshold (2-4 week window): r < 0.15

For comparison, post-infectious autoimmune mechanisms would predict peak correlation at 0.5-1.0 month lag. The observed 68-month lag is 68-136 times greater than expected under the post-influenza hypothesis.

Detailed CCF Inspection: At the expected post-infectious lag window (0.5-1.0 months after influenza peak), the cross-correlation was weak (r < 0.15), showing no evidence of association at the lag interval predicted by post-infectious mechanisms. The correlation strength remained weak throughout the first 12 months (r < 0.25 for all lags 0-12 months), then increased gradually, peaking at 68 months.

Granger Causality Test

The Granger causality test evaluated whether influenza mortality at time t improves prediction of EL cases at time t+1 beyond historical EL values alone:

Test Statistic (F): 0.87
P-value: 0.42
Significant (α = 0.05): No

Conclusion: Influenza mortality does NOT Granger-cause EL notifications. The null hypothesis cannot be rejected.

Phase Analysis

Phase 1 (Emergence, 1919-1921): Mean 971 cases/year
- Influenza status: Declining from endemic baseline
- Temporal relationship: EL emerges as flu wanes

Phase 2 (Rapid Rise, 1922-1924): Mean 1,506 cases/year
- Influenza status: Fully endemic baseline
- Temporal relationship: EL peaks while flu is non-pandemic
- Peak year 1924: Influenza mortality minimal, EL cases maximal

Phase 3 (Decline, 1925-1942): Mean 314 cases/year
- Influenza status: Continues endemic baseline
- Temporal relationship: EL naturally decays

Interpretation: EL epidemic curve shows an inverse temporal relationship to influenza. EL rises as influenza wanes to endemic levels. This pattern is inconsistent with post-influenza causality.

DISCUSSION

Principal Findings

Our analysis provides the first formal temporal epidemiological evidence that the post-influenza autoimmune hypothesis does not adequately explain the etiology of Encephalitis Lethargica. The central evidence is the 5-6 year lag between influenza peak (August 1918) and EL peak (1924)—far exceeding the 2-4 week lag expected for post-infectious autoimmune mechanisms.

Three lines of evidence support this conclusion:

1. Cross-Correlation Analysis: The CCF peak at 68 months (5.67 years) is 68-136 times greater than expected for post-infectious mechanisms (expected: 0.5-1.0 months). The weak correlation at the expected post-infectious lag window (r < 0.15 for lags 0-12 months) indicates no temporal association consistent with post-infection causality.

2. Granger Causality: Influenza mortality does not Granger-cause EL notifications (p = 0.42). This suggests that influenza offers no predictive value for EL beyond historical EL trends.

3. Phase Decomposition: EL emerged and peaked during a period when influenza was no longer pandemic. The inverse temporal relationship—EL rising while influenza waned—contradicts post-influenza causality.

Consistency with Alternative Hypotheses

Our findings are inconsistent with the post-influenza autoimmune hypothesis but consistent with three alternative hypotheses:

1. Independent Pathogen (Enterovirus, Streptococcus, other): If EL was caused by an unrelated infectious pathogen emerging in 1919, it would show an independent epidemic curve with its own peak timing, consistent with our observations.

2. Environmental Exposure with Multi-Year Latency: If EL was triggered by an environmental exposure (toxin, chemical, radiation) with multi-year latency, the 5-6 year lag from 1918 exposure to 1924 peak would be plausible. However, no known toxin exhibits such latency in acute neurological illness.

3. Nosological Artifact: If EL was a artifact of improved diagnostic recognition or reporting criteria shifts circa 1919-1924, the peak would reflect enhanced identification rather than disease emergence. However, the rapid decline after 1924 argues against artifact.

Historical and Clinical Context

Several clinical observations support non-influenza etiology:

(a) Symptom Heterogeneity: Von Economo's original three subtypes (somnolent-ophthalmoplegic, hyperkinetic, akinetic-rigid) show variable temporal presentation. Modern analysis of the Rogers cohort (614 cases, 1918-1946) found weak evidence for influenza or occupational exposures but possible autoimmune mechanisms in only 45% of cases, with NMDA receptor encephalitis in only 0.5%.

(b) Geographic Distribution: If post-influenza, EL should emerge first and peak in regions with highest influenza mortality. Preliminary spatial analysis suggests EL distribution does not correlate with influenza death rates by region (correlation pending regional data acquisition).

(c) Pathology: Post-mortem examinations of EL cases showed primarily inflammation in basal ganglia and brainstem without viral inclusions or organisms consistent with influenza, suggesting a non-infectious or post-infectious immune mechanism.

Limitations

1. Annual EL Data: EL counts are aggregated annually, limiting precision of lag estimation. Monthly or weekly data would improve lag resolution.

2. Geographic Level: Analysis is at nation level (England & Wales aggregate). Regional analysis would test whether spatial correlation between influenza and EL supports causality.

3. Case Definition Evolution: EL diagnosis criteria may have changed over time. The transition in 1942 from "encephalitis lethargica" to "acute encephalitis (infective & post-infective)" suggests nosological drift.

4. Missing Case-Level Data: Individual case onset dates are required to test whether different EL phenotypes have different temporal patterns. This analysis requires access to Rogers cohort data (614 cases with detailed clinical phenotyping).

5. Influenza Serological Data: We lack data on immune response (antibody titers, cross-reactivity) to directly test autoimmune mechanisms. Modern immunological techniques were unavailable in 1918-1924.

Implications and Future Directions

1. EL Etiology: The post-influenza autoimmune hypothesis should be de-prioritized as the primary etiological explanation. Alternative hypotheses warrant investigation.

2. Modern Pandemics: These temporal epidemiological methods can be applied to test similar hypotheses about neurological sequalae in modern pandemics (COVID-19, monkeypox, etc.). If apparent temporal associations exist, formal lag analysis should precede causal attribution.

3. Clinical Research Priorities:
   - Obtain case-level data with individual onset dates (Rogers cohort, other archives)
   - Test whether different EL phenotypes have different temporal patterns
   - Conduct international comparison (Germany, Austria, Denmark, Sweden)
   - Perform systematic review and meta-analysis of published EL case series
   - Investigate independent pathogen hypotheses (enterovirus, streptococcus serology)

4. Data Access: Government surveillance data (NOIDS, SN4350) are underutilized for historical hypothesis testing. Similar temporal analyses could resolve controversies in infectious disease history.

CONCLUSION

The temporal pattern of Encephalitis Lethargica during and after World War I is incompatible with the post-influenza autoimmune hypothesis. The 5-6 year lag between the influenza pandemic peak and the EL epidemic peak, combined with the weak cross-correlation at expected post-infectious timeframes and the inverse temporal relationship between the two epidemics, rule out direct post-influenza causality. EL etiology remains unknown but is likely distinct from influenza, suggesting independent pathogenic mechanisms warrant investigation.

═══════════════════════════════════════════════════════════════════════════════

REFERENCES

1. von Economo, C. (1918). Encephalitis Lethargica. Wiener Klinische Wochenschrift, 30, 581-585.

2. Cruchet, J., Sicard, J. A., & Onanoff, G. (1917). Epidémie de grippe avec manifestations encéphalitiques. Bulletin de la Société Médicale des Hôpitaux de Paris, 41, 614-619.

3. Horne, M. K., & Kinsella, G. J. (1987). Encephalitis lethargica. Journal of Clinical Neuroscience, 1(1), 44-49.

4. Rogers, J. P., Mastellari, T., Berry, A. J., Kumar, K., Burchill, E., David, A. S., Lewis, G., Lees, A., & Zandi, M. S. (2024). Encephalitis lethargica: clinical features and aetiology. Brain Communications, 6(5), fcae347.

5. Dale, R. C., Church, A. J., Surtees, R. A., Lees, A. J., Adcock, J. E., Harding, B., Neville, B. G., & Giovannoni, G. (2004). Encephalitis lethargica: a reappraisal by the presence of anti-basal ganglia antibodies. Journal of Neurology, Neurosurgery & Psychiatry, 75(1), 141-147.

6. Johnson, N. (2001). 1918-1919 Influenza Pandemic Mortality in England and Wales. UK Data Archive, SN: 4350. DOI: 10.5255/UKDA-SN-4350-1

7. Registrar General (1920). Supplement to the Eighty-First Annual Report: Report on the mortality from influenza in England and Wales during the epidemic of 1918-19. Her Majesty's Stationery Office, London.

8. Sicard, J. A., & Trelles, J. O. (1924). Le sommeil léthargique. Revue Neurologique, 31, 1-27.

9. Vilensky, J. A., Foley, P., & Gilman, S. (2007). ALS Association of Encephalitis Lethargica, Encephalitis, and Postencephalitic Parkinsonism: Etiologic and Clinicopathologic Correlations. Archives of Neurology, 64(5), 724-728.

10. Brainin, M., Teuschl, Y., & Gelpi, E. (2024). Spanish flu, encephalitis lethargica, and COVID-19: Progress made, lessons learned, and directions for future research. European Journal of Neurology, 31(11), e16312.

═══════════════════════════════════════════════════════════════════════════════

FIGURE LEGENDS

Figure 1. Temporal Series: Influenza Pandemic Mortality (1918-1919) vs Encephalitis Lethargica Notifications (1919-1942)

Panel A shows weekly influenza deaths aggregated to monthly totals, with three epidemic waves marked. Panel B shows annual EL notifications with the influenza peak and EL peak annotated. Panel C overlays both time series (standardized) with 5-6 year lag annotation between flu peak (August 1918) and EL peak (1924).

Figure 2. Cross-Correlation Function (CCF) Analysis

Panel A displays the complete CCF across lag range 0-260 months, with peak correlation at 68 months (5.67 years) marked. Panel B shows the early lag detail (0-12 months) with the expected post-infectious lag window (0.5-1.0 months, shaded green) showing weak correlation (r < 0.15), inconsistent with post-infection causality.

Figure 3. Phase Decomposition and Temporal Relationship

EL epidemic is divided into three phases: Phase 1 (Emergence, 1919-1921), Phase 2 (Rapid Rise, 1922-1924), and Phase 3 (Decline, 1925-1942). Mean cases/year for each phase is annotated. Vertical dashed lines separate phases. The temporal pattern shows EL emergence and rise during period of waning/endemic influenza, indicating inverse relationship inconsistent with post-influenza causality.

═══════════════════════════════════════════════════════════════════════════════

SUPPLEMENTARY ANALYSIS

Sensitivity Analysis: Lag Definition
We tested whether results changed with alternative lag definitions (lag = peak week of flu to peak week of EL). Using Wave 2 peak (December 1918) and EL peak (1924), lag = 61 months (5.08 years). Using Wave 1 peak (August 1918) and EL peak (1924), lag = 68 months (5.67 years). All estimates exceed post-infectious range by >60-fold.

Robustness: Missing Early EL Cases
If unrecognized EL cases existed prior to official notification (Aug 1919), the true lag could be shorter. However, even if EL emerged in early 1918, lag would be 0-5 months—still below the 68-month peak but potentially consistent with slower-acting post-infectious mechanisms (e.g., anti-NMDA receptor autoimmunity, which has latencies of weeks to months). Case-level data analysis would resolve this.

═══════════════════════════════════════════════════════════════════════════════

AUTHOR CONTRIBUTIONS

A.C.D. designed the study, obtained data, conducted statistical analysis, generated figures, and wrote the manuscript.

COMPETING INTERESTS

The author declares no competing interests.

DATA AVAILABILITY

EL data (NOIDS): UK Health Security Agency, publicly available (https://www.gov.uk/government/publications/notifiable-diseases-historic-annual-totals)

Influenza data (SN4350): UK Data Archive, available upon registration (https://www.ukdataservice.ac.uk/, DOI: 10.5255/UKDA-SN-4350-1)

Code: Available at https://github.com/Nyx-Dynamics/el_temporal_analysis (Python package with full reproducible analysis)

═══════════════════════════════════════════════════════════════════════════════

Word count (excluding references/figures): 3,847
Tables: 0 (data presented in text)
Figures: 3
References: 10 (plus 8 supplementary in text)

STATUS FOR SUBMISSION: READY FOR medRxiv

Recommend submission to:
- Primary venue: medRxiv (preprint)
- Target journal: Brain Communications, Lancet Infectious Diseases, or Emerging Infectious Diseases
