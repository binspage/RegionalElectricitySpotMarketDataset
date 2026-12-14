# Data Dictionary - Regional Electricity Spot Market Dataset

## Overview

This document provides detailed descriptions of all columns in the Regional Electricity Spot Market Dataset.

**Note:** All numerical values have been desensitized through affine transformations. The transformations preserve statistical properties and temporal patterns but mask absolute values.

---

## Time Columns

### `datetime`
- **Type:** datetime (ISO 8601 format: YYYY-MM-DD HH:MM:SS)
- **Description:** Timestamp for each 15-minute interval
- **Range:** 2025-01-01 00:00:00 to 2026-09-12 23:45:00
- **Resolution:** 15 minutes (96 intervals per day)

### `hour`
- **Type:** integer
- **Range:** 0-23
- **Description:** Hour of the day
- **Usage:** Useful for analyzing daily patterns and hour-of-day effects

### `minute`
- **Type:** integer
- **Values:** 0, 15, 30, 45
- **Description:** Minute within the hour
- **Usage:** Combined with `hour` for precise time identification

### `day_of_week`
- **Type:** integer
- **Range:** 0-6 (0=Monday, 6=Sunday)
- **Description:** Day of the week
- **Usage:** Weekend vs. weekday analysis, day-of-week effects

### `is_weekend`
- **Type:** integer (binary)
- **Values:** 0 (weekday), 1 (weekend)
- **Description:** Binary indicator for weekend days
- **Usage:** Simple weekend detection for feature engineering

### `month`
- **Type:** integer
- **Range:** 1-12
- **Description:** Calendar month
- **Usage:** Seasonal analysis, monthly patterns

### `quarter`
- **Type:** integer
- **Range:** 1-4
- **Description:** Calendar quarter
- **Usage:** Quarterly analysis, seasonal decomposition

---

## Price Columns

**Important:** All price values are desensitized using the transformation:
```
P_desensitized = P_original × 0.01 + 50.0
```

### `day_ahead_node_price_cny_per_mwh`
- **Type:** float
- **Unit:** Desensitized CNY/MWh
- **Description:** Day-ahead nodal electricity price
- **Typical Range (Desensitized):** ~49-68
- **Usage:** Target variable for day-ahead price forecasting
- **Notes:** Reflects market clearing price for next-day delivery

### `real_time_node_price_cny_per_mwh`
- **Type:** float
- **Unit:** Desensitized CNY/MWh
- **Description:** Real-time (intra-day) nodal electricity price
- **Typical Range (Desensitized):** ~49-68
- **Usage:** Target variable for real-time price forecasting
- **Notes:** More volatile than day-ahead prices; reflects actual delivery costs

### `day_ahead_settlement_price_cny_per_mwh`
- **Type:** float
- **Unit:** Desensitized CNY/MWh
- **Description:** Day-ahead settlement price
- **Typical Range (Desensitized):** ~48-61
- **Usage:** Financial settlement calculations
- **Notes:** May differ from node price due to congestion and losses

### `real_time_settlement_price_cny_per_mwh`
- **Type:** float
- **Unit:** Desensitized CNY/MWh
- **Description:** Real-time settlement price
- **Typical Range (Desensitized):** ~49-66
- **Usage:** Financial settlement calculations
- **Notes:** Final price used for real-time market transactions

---

## Generation Forecast Columns

**Desensitization Transformation:**
```
P_desensitized = P_original × 0.1 + 100.0
```

### `forecast_total_generation_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Total system generation forecast
- **Usage:** System-wide generation planning
- **Correlation:** Strongly correlated with load forecast

### `forecast_local_wind_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Local wind power generation forecast
- **Usage:** Wind integration analysis, renewable forecasting
- **Characteristics:** High volatility, weather-dependent

### `forecast_local_solar_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Local solar power generation forecast
- **Usage:** Solar integration analysis, diurnal pattern studies
- **Characteristics:** Strong diurnal pattern, zero at night

### `forecast_local_thermal_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Local thermal power generation forecast
- **Usage:** Thermal dispatch planning, emission inventories
- **Characteristics:** Baseload-like, flexible ramping

### `forecast_local_hydro_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Local hydroelectric power forecast
- **Usage:** Hydro dispatch, seasonal analysis
- **Characteristics:** Seasonal variation, reservoir-dependent

---

## Reserve Forecast Columns

### `forecast_positive_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Positive (upward) reserve requirement forecast
- **Usage:** System reliability analysis, reserve sizing
- **Notes:** Capacity to increase generation when needed

### `forecast_negative_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Negative (downward) reserve requirement forecast
- **Usage:** System reliability analysis, renewable integration
- **Notes:** Capacity to decrease generation when needed

### `forecast_primary_frequency_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Primary frequency response reserve forecast
- **Usage:** Frequency stability analysis, grid services
- **Notes:** Fast-acting reserve for immediate frequency deviation

---

## Other Forecast Columns

### `forecast_pumped_storage_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Pumped hydro storage output forecast
- **Usage:** Energy storage dispatch optimization
- **Characteristics:** Can be negative (pumping mode) or positive (generating)

### `forecast_hydro_with_pumped_storage_total_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Total hydroelectric output including pumped storage
- **Usage:** Comprehensive hydro resource analysis
- **Notes:** Sum of conventional hydro and pumped storage

### `spot_new_energy_forecast_day0_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** New energy (wind + solar) forecast for current day
- **Usage:** Day-ahead renewable integration planning
- **Scope:** All new energy resources in the system

### `spot_new_energy_forecast_day1_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** New energy forecast for next day (D+1)
- **Usage:** Multi-day renewable forecasting
- **Notes:** Longer lead time, generally less accurate

### `spot_new_energy_forecast_day2_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** New energy forecast for day after next (D+2)
- **Usage:** Long-term renewable planning
- **Notes:** Longest lead time, highest uncertainty

### `forecast_system_solar_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** System-wide solar power output forecast
- **Usage:** Regional solar integration studies
- **Notes:** May include distributed and utility-scale solar

### `forecast_system_wind_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** System-wide wind power output forecast
- **Usage:** Regional wind integration studies
- **Notes:** May include onshore and offshore wind

---

## Load Forecast Columns

### `forecast_dispatchable_load_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Dispatchable (controllable) load forecast
- **Usage:** Load forecasting, demand response analysis
- **Notes:** Load that can be controlled or curtailed

### `forecast_category_a_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Category A power source forecast
- **Usage:** Power source mix analysis
- **Notes:** Category A typically refers to large centralized generators

### `forecast_category_b_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Category B power source forecast
- **Usage:** Power source mix analysis
- **Notes:** Category B typically refers to smaller distributed generators

### `forecast_local_power_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Local power output forecast
- **Usage:** Local generation adequacy analysis
- **Notes:** Excludes imported power from other regions

### `forecast_inter_regional_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional power transmission forecast
- **Usage:** Inter-regional power flow analysis
- **Notes:** Major inter-regional transmission initiative

### `forecast_cross_border_interconnection_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Cross-border interconnection power forecast
- **Usage:** Cross-border power trade analysis
- **Notes:** Negative values indicate power export

---

## Actual Generation Columns

### `actual_local_wind_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local wind power generation
- **Usage:** Validation of wind forecasts, curtailment analysis

### `actual_local_solar_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local solar power generation
- **Usage:** Validation of solar forecasts, performance analysis

### `actual_local_thermal_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local thermal power generation
- **Usage:** Thermal dispatch validation, emission tracking

### `actual_local_hydro_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local hydroelectric generation
- **Usage:** Hydro dispatch validation, water resource management

### `actual_local_biomass_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local biomass power generation
- **Usage:** Renewable energy mix analysis
- **Notes:** Often has lower temporal resolution in raw data

### `actual_local_other_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local other power generation
- **Usage:** Residual generation analysis
- **Notes:** Includes waste-to-energy, marine, and other sources

### `actual_total_generation_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual total system generation
- **Usage:** System balance verification, load following analysis
- **Relationship:** Should approximately equal total load + losses

### `actual_system_dispatchable_load_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual system dispatchable load
- **Usage:** Load validation, demand response evaluation

### `actual_new_energy_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual total new energy output
- **Usage:** Renewable penetration analysis, curtailment studies

### `actual_hydro_with_pumped_storage_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual hydro output including pumped storage
- **Usage:** Hydro resource utilization analysis

---

## Actual Reserve Columns

### `actual_positive_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual positive reserve provided
- **Usage:** Reserve adequacy verification

### `actual_negative_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual negative reserve provided
- **Usage:** Reserve adequacy verification

### `actual_primary_frequency_reserve_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual primary frequency response provided
- **Usage:** Frequency stability assessment

---

## Inter-Regional Transmission Columns

**Enhanced Desensitization:**
These columns use a different transformation with noise addition for additional protection.

### `actual_inter_regional_dc_channel_1_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 1 actual power flow
- **Usage:** Inter-regional power flow analysis

### `actual_inter_regional_dc_channel_2_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 2 actual power flow

### `actual_inter_regional_total_1_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional total power transmission 1

### `actual_inter_regional_dc_channel_3_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 3 actual power flow
- **Notes:** Ultra-high voltage DC link

### `actual_inter_regional_dc_channel_4_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 4 actual power flow

### `actual_inter_regional_dc_channel_5_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 5 actual power flow

### `actual_inter_regional_hydro_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional hydro power transmission

### `actual_inter_regional_dc_channel_6_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 6 actual power flow

### `actual_inter_regional_dc_channel_7_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 7 actual power flow

### `actual_inter_regional_dc_channel_8_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional DC transmission channel 8 actual power flow

### `actual_inter_regional_total_2_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Inter-regional combined transmission total

### `actual_inter_regional_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Total inter-regional power transmission
- **Usage:** Aggregate inter-regional power flow analysis
- **Notes:** Sum of all individual channels

---

## Actual Load Columns

### `actual_dispatchable_load_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual dispatchable load
- **Usage:** Load validation, demand response assessment

### `actual_category_a_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual Category A power consumption
- **Usage:** Load composition analysis

### `actual_category_b_power_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual Category B power consumption
- **Usage:** Load composition analysis

### `actual_local_power_output_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual local power output
- **Usage:** Local generation adequacy verification

### `actual_cross_border_interconnection_mw`
- **Type:** float
- **Unit:** Desensitized MW
- **Description:** Actual cross-border interconnection power flow
- **Usage:** Cross-border power trade analysis
- **Sign Convention:** Positive = import, Negative = export

---

## Data Quality Notes

### Missing Values
- Original data contained some missing values
- Missing values were handled using forward fill (ffill) followed by backward fill (bfill)
- Users should be aware that imputed values may not reflect true conditions

### Outliers
- Outliers were preserved to maintain real market phenomena
- Extreme price spikes may represent genuine market conditions
- Users should apply appropriate outlier detection if needed

### Temporal Coverage
- Continuous 15-minute intervals with no gaps
- Some features may have lower effective resolution due to data availability

### Desensitization Artifacts
- Transformation may introduce artificial patterns at boundaries
- Correlation structures are preserved but absolute values are masked
- Noise addition in some columns may affect high-frequency analysis

---

## Recommended Usage Patterns

### For Price Forecasting
1. Use `forecast_*` columns as features
2. Use `actual_*` columns for validation
3. Target: `real_time_node_price_cny_per_mwh` or `day_ahead_node_price_cny_per_mwh`
4. Apply time-series cross-validation

### For Load Forecasting
1. Use historical load patterns with weather data (if available externally)
2. Target: `actual_dispatchable_load_mw`
3. Consider day-of-week and seasonal effects

### For Renewable Integration Studies
1. Compare forecast vs. actual renewable output
2. Analyze curtailment patterns
3. Study impact on prices and reserve requirements

---

## Version History

- **v1.0.0** (2026-12-14): Initial release with 62 features
- Future versions may add:
  - Weather data integration
  - More granular nodal information
  - Extended temporal coverage

---

## Contact

For questions about this data dictionary, please:
1. Open an issue on GitHub
2. Contact: [your.email@example.com]

Last updated: 2026-12-14