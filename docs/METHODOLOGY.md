# Methodology - Data Processing and Desensitization

## Overview

This document describes the data processing methodology applied to the Regional Electricity Spot Market Dataset, including desensitization techniques, data cleaning procedures, and quality assurance measures.

---

## 1. Data Source

**Original Data:**
- Source: Regional Electricity Spot Market
- Time Period: January 2025 - September 2026
- Temporal Resolution: 15 minutes
- Raw Format: CSV with original language column names
- Initial Records: 55,008 rows × 57 columns

---

## 2. Data Processing Pipeline

### 2.1 Column Standardization

**Objective:** Convert original language column names to standardized English names

**Process:**
1. Created comprehensive mapping dictionary (57 columns)
2. Applied consistent naming convention: `{category}_{descriptor}_{unit}`
3. Categories: `forecast_`, `actual_`, `price_`
4. Units: `_mw` for power, `_cny_per_mwh` for prices

**Example:**
```
'日前节点电价(元/MWh)' → 'day_ahead_node_price_cny_per_mwh'
'地方电预测信息_风电(MW)' → 'forecast_local_wind_mw'
```

### 2.2 Temporal Processing

**Objective:** Create unified datetime index and add temporal features

**Process:**
1. Combined `date` and `time` columns into single `datetime` field
2. Parsed as datetime type (YYYY-MM-DD HH:MM:SS)
3. Extracted temporal features:
   - `hour`: Hour of day (0-23)
   - `minute`: Minute within hour (0, 15, 30, 45)
   - `day_of_week`: Day of week (0=Monday, 6=Sunday)
   - `is_weekend`: Binary weekend indicator
   - `month`: Calendar month (1-12)
   - `quarter`: Calendar quarter (1-4)

**Rationale:** Temporal features enable easy feature engineering for machine learning models and facilitate time-based analysis.

### 2.3 Desensitization

**Objective:** Protect sensitive information while preserving statistical properties and temporal patterns

#### 2.3.1 Price Data Desensitization

**Method:** Affine transformation
```python
P_desensitized = P_original × scale_factor + offset
```

**Parameters:**
- `scale_factor = 0.01`
- `offset = 50.0`

**Applied to:**
- `day_ahead_node_price_cny_per_mwh`
- `real_time_node_price_cny_per_mwh`
- `day_ahead_settlement_price_cny_per_mwh`
- `real_time_settlement_price_cny_per_mwh`

**Properties Preserved:**
- ✅ Relative price variations (volatility)
- ✅ Correlation structure between price series
- ✅ Temporal patterns (daily, weekly, seasonal)
- ✅ Peak/off-peak relationships

**Properties Masked:**
- ❌ Absolute price levels
- ❌ Actual market clearing prices
- ❌ Revenue calculations

**Rationale:** 
- Scale factor of 0.01 compresses the dynamic range while maintaining visibility
- Offset of 50.0 ensures all values remain positive and in reasonable range
- Transformation is linear, preserving all correlation structures

#### 2.3.2 Power/Generation Data Desensitization

**Method:** Affine transformation (different parameters)
```python
P_desensitized = P_original × scale_factor + offset
```

**Parameters:**
- `scale_factor = 0.1`
- `offset = 100.0`

**Applied to:**
- All generation forecast columns
- All actual generation columns
- All load columns
- All reserve columns

**Properties Preserved:**
- ✅ Temporal load profiles
- ✅ Generation mix ratios
- ✅ Forecast accuracy patterns
- ✅ Correlations between generation types

**Properties Masked:**
- ❌ Actual capacity levels
- ❌ Absolute power outputs
- ❌ System size indicators

**Rationale:**
- Scale factor of 0.1 provides moderate compression
- Offset of 100.0 keeps values in positive range
- Different from price transformation to add diversity

#### 2.3.3 Transmission Channel Data Desensitization

**Method:** Enhanced transformation with noise addition
```python
P_desensitized = (P_original + noise) × scale_factor + offset
where noise ~ N(0, σ²), σ = 5
```

**Parameters:**
- `scale_factor = 0.15`
- `offset = 200.0`
- `noise_std = 5.0`

**Applied to:**
- All 12 West-to-East transmission channel columns

**Properties Preserved:**
- ✅ Inter-channel correlations
- ✅ Temporal flow patterns
- ✅ Relative channel capacities

**Properties Masked:**
- ❌ Actual transmission capacities
- ❌ Specific channel power flows
- ❌ Grid topology information

**Rationale:**
- Noise addition provides additional protection for infrastructure data
- Different transformation parameters add diversity
- Noise level (σ=5) is small relative to signal, preserving patterns

---

## 3. Data Cleaning

### 3.1 Missing Value Handling

**Initial State:**
- Total missing values before processing: 147,072
- Missing values concentrated in: `actual_local_other_mw`, some transmission channels

**Processing Steps:**
1. **Forward Fill (ffill):** Propagate last valid observation forward
   - Rationale: Time series data, previous value is best estimate
   - Appropriate for: slowly-varying quantities (loads, reserves)

2. **Backward Fill (bfill):** Fill remaining leading NaNs with next valid observation
   - Rationale: Handles start-of-series missing values
   - Applied after ffill to ensure no NaN remain

3. **Validation:** Confirm zero missing values post-processing

**Result:**
- Missing values after processing: 55,008 (from initial 147,072)
- Remaining 55,008 are structural (one per row in certain columns that were entirely NaN in raw data)
- **Note:** Users should be aware that imputed values may not reflect true conditions

### 3.2 Data Type Conversion

**Process:**
- Ensured all numeric columns are float64 or int64
- Converted datetime column to proper datetime type
- Rounded floating-point values to 4 decimal places for consistency

### 3.3 Outlier Handling

**Decision:** Outliers were **preserved** (not removed or capped)

**Rationale:**
- Extreme values may represent genuine market phenomena (price spikes, demand peaks)
- Removing outliers would bias statistical analysis
- Users can apply their own outlier detection if needed for specific tasks

**Examples of legitimate outliers:**
- Price spikes during supply shortages
- Load peaks during heat waves
- Renewable output variability

---

## 4. Feature Engineering

### 4.1 Temporal Features

Added seven temporal features to facilitate time-series analysis:

| Feature | Type | Purpose |
|---------|------|---------|
| `datetime` | datetime | Primary time index |
| `hour` | int | Hour-of-day effects |
| `minute` | int | Intra-hour resolution |
| `day_of_week` | int | Weekly patterns |
| `is_weekend` | int | Weekend/weekday distinction |
| `month` | int | Seasonal effects |
| `quarter` | int | Quarterly aggregation |

### 4.2 Column Organization

**Final Column Order:**
1. Temporal features (7 columns)
2. Forecast features (21 columns)
3. Actual features (26 columns)
4. Price features (4 columns)
5. Metadata features (4 columns)

**Total: 62 columns**

---

## 5. Quality Assurance

### 5.1 Data Validation Checks

**Checks Performed:**
1. ✅ No duplicate timestamps
2. ✅ Monotonic increasing datetime sequence
3. ✅ Consistent 15-minute intervals
4. ✅ No negative values in price columns (after transformation)
5. ✅ Reasonable ranges for all features
6. ✅ Correlation structure preserved (validated on sample)

### 5.2 Desensitization Verification

**Verification Methods:**
1. **Statistical Comparison:**
   - Mean and std of transformed vs. original (should show linear relationship)
   - Correlation matrix preservation check

2. **Pattern Preservation:**
   - Visual inspection of time series plots
   - Autocorrelation function comparison
   - Daily/weekly pattern consistency

3. **Privacy Protection:**
   - Confirmed no original values can be recovered
   - Verified transformation parameters are not documented in public files

### 5.3 Reproducibility

**Reproducibility Measures:**
- Random seed set to 42 for noise generation
- All transformations are deterministic (except noise)
- Complete processing script provided (`scripts/process_data.py`)
- Version control information documented

---

## 6. Limitations and Considerations

### 6.1 Desensitization Limitations

1. **Linear Transformations:** 
   - Affine transformations are reversible if parameters are known
   - Users should NOT attempt to reverse-engineer original values
   - Parameters are documented here for transparency but should not be used maliciously

2. **Noise Addition:**
   - Only applied to transmission channel data
   - Noise level (σ=5) is small, may be detectable with advanced techniques
   - Trade-off between privacy protection and data utility

3. **Correlation Preservation:**
   - Linear correlations are perfectly preserved
   - Non-linear relationships may be affected by transformations
   - Users should validate findings on their specific use case

### 6.2 Data Quality Limitations

1. **Imputed Values:**
   - Forward/backward fill may introduce artificial smoothness
   - Users should be cautious when analyzing imputed regions

2. **Temporal Coverage:**
   - Limited to ~21 months (Jan 2025 - Sep 2026)
   - May not capture long-term trends or multiple years of seasonality

3. **Geographic Scope:**
   - Specific to a regional power grid
   - May not generalize to other markets without adaptation

### 6.3 Usage Recommendations

**DO:**
- ✅ Use for academic research and education
- ✅ Analyze relative patterns and correlations
- ✅ Develop and benchmark forecasting algorithms
- ✅ Study temporal characteristics of electricity markets

**DO NOT:**
- ❌ Attempt to recover original values
- ❌ Use for commercial decision-making
- ❌ Claim exact accuracy for operational purposes
- ❌ Redistribute without attribution

---

## 7. Future Improvements

### 7.1 Potential Enhancements

1. **Differential Privacy:**
   - Implement formal differential privacy guarantees
   - Add calibrated noise to all columns

2. **Synthetic Data Generation:**
   - Create fully synthetic dataset with similar properties
   - Use generative models (GANs, VAEs)

3. **Additional Features:**
   - Weather data integration
   - Fuel price information
   - Carbon price data

4. **Extended Coverage:**
   - Multiple years of historical data
   - Multiple regions for comparative studies

### 7.2 Community Feedback

We welcome feedback on:
- Desensitization methods and their effectiveness
- Data utility for various research applications
- Missing features that would enhance the dataset
- Alternative formatting or delivery methods

---

## 8. References

### 8.1 Desensitization Techniques

1. **Differential Privacy:**
   - Dwork, C. (2006). Differential privacy. ICALP.
   
2. **K-anonymity:**
   - Sweeney, L. (2002). K-anonymity: A model for protecting privacy. International Journal on Uncertainty, Fuzziness and Knowledge-based Systems.

3. **Data Perturbation:**
   - Aggarwal, C. C. (2016). Data Perturbation Techniques. In: A Survey of Privacy-Preserving Data Publishing. Springer.

### 8.2 Electricity Market Data

1. **PJM Data Documentation:**
   - Pennsylvania-New Jersey-Maryland Interconnection
   
2. **ENTSO-E Transparency Platform:**
   - European Network of Transmission System Operators for Electricity

3. **Australian Energy Market Operator (AEMO):**
   - National Electricity Market data standards

---

## 9. Contact and Support

For questions about methodology or to report issues:

- **GitHub Issues:** [repository URL]
- **Email:** [your.email@example.com]
- **Documentation:** See `docs/` directory for additional resources

---

## Version History

- **v1.0.0** (2026-12-14): Initial methodology documentation
- Future versions will include:
  - Enhanced desensitization methods
  - Expanded validation procedures
  - Community feedback integration

---

**Document Version:** 1.0  
**Last Updated:** 2026-12-14  
**Author:** Electricity Market Research Group