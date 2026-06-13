# Data Request: UK Data Archive Study SN4350
## 1918-1919 Influenza Pandemic Mortality in England and Wales

### Request Details

**Study:** Johnson, N. (2001). 1918-1919 Influenza Pandemic Mortality in England and Wales. UK Data Archive [distributor], SN: 4350, http://dx.doi.org/10.5255/UKDA-SN-4350-1

**Data Required:**
- Weekly influenza mortality (number of deaths + crude death rates)
- All 333 administrative units (counties, county boroughs, London boroughs, urban districts, metropolitan boroughs)
- Full time period: 22 June 1918 – 10 May 1919 (46 weeks)

**Format Requested:** CSV or Excel with columns:
1. Week ending date (YYYY-MM-DD)
2. Administrative unit (name + type)
3. Number of deaths
4. Crude death rate (per 1,000)

---

## Planned Analysis: Cross-Temporal Correlation

### Objective
Test the post-influenza autoimmune hypothesis for Encephalitis Lethargica by examining temporal relationship between H1N1 mortality waves and EL case emergence/peak.

### Comparative Datasets

#### Dataset A: EL Notifications (Now Available)
```
Year    Cases
1919    552     (Aug-Dec only)
1920    890
1921    1,470
1922    454
1923    1,025
1924    5,039   ← PEAK
1925    2,635
...
1942    146
```
Source: UK Health Security Agency, Notifiable diseases historic annual totals (1912-1981)

#### Dataset B: Influenza Mortality (To Be Acquired)
```
Week ending:    Deaths    Death Rate
1918-06-22      X         Y
1918-06-29      X         Y
...
1919-05-10      X         Y
```
Source: UK Data Archive SN4350 (Registrar General's 1920 report)

---

## Analysis Workflow

### Step 1: Data Processing
1. Convert SN4350 weekly data to monthly aggregates (for comparison with annual EL data)
2. Calculate influenza death rate trends by wave (Wave 1, 2, 3)
3. Identify peak mortality weeks by region

### Step 2: Temporal Analysis
1. **Lag detection:** Calculate cross-correlation between influenza mortality (lagged 0, 4, 8, 12, 26, 52 weeks) and EL case emergence (1919)
2. **Phase alignment:** Compare:
   - Influenza wave peaks (June 1918, Sept-Oct 1918, Jan-Feb 1919)
   - EL emergence start (August 1919)
   - EL peak formation (1922-1924)

3. **Hypothesis test:**
   ```
   NULL: EL peak temporally associated with flu peak (0-12 week lag)
   ALT: EL peak is independent (5+ year lag)
   ```

### Step 3: Spatial Analysis (if regional EL data available)
1. Regions with highest flu mortality → compare to EL emergence timing
2. Test whether EL cases cluster in regions with prior high flu mortality
3. Calculate spatial correlation between flu death rates and EL incidence by region

### Step 4: Statistical Inference
1. **Cross-correlation function (CCF)** at multiple lags
2. **Granger causality test** (Does flu mortality Granger-cause EL?)
3. **Bayesian lag model** to estimate posterior probability of different lag hypotheses

---

## Expected Outputs

1. **Time series plot:** Overlaid EL notifications and influenza weekly deaths (with lag windows)
2. **Cross-correlation heatmap:** Lags (0-260 weeks) vs correlation strength
3. **Statistical table:** Lag, correlation coefficient, p-value, 95% CI
4. **Conclusion statement:** Probability that EL is post-influenza (quantified)

---

## Significance

This analysis will provide the first formal temporal epidemiological test of the post-influenza hypothesis for EL using public, verifiable government data.

**If lag ≤ 12 weeks:** Supports post-influenza autoimmune mechanism
**If lag 5-10 years:** Rules out post-infectious mechanism; supports independent etiology

---

## Access Information

**UK Data Archive Contact:**
- URL: www.data-archive.ac.uk
- Help desk: hds@essex.ac.uk
- Study DOI: http://dx.doi.org/10.5255/UKDA-SN-4350-1
- Registration: Required (free, educational/research use)

**Citation:**
Johnson, N., 1918-1919 Influenza Pandemic Mortality in England and Wales [computer file]. Colchester, Essex: UK Data Archive [distributor], July 2001. SN: 4350.

**Copyright:**
Crown copyright held jointly with Niall Johnson. Crown copyright material reproduced by permission of the Controller of Her Majesty's Stationery Office.
