# Regional Electricity Spot Market Dataset

A comprehensive electricity spot market dataset from a regional power grid, designed for electricity price forecasting research, power system analysis, and machine learning benchmarking.

## Overview

This dataset provides **15-minute resolution** electricity market data spanning from **January 2025 to September 2026** (approximately 21 months), containing:

- **55,008 records** with 62 features
- **Nodal prices** (day-ahead and real-time)
- **Generation forecasts and actuals** across multiple technology types
- **Load forecasts and actuals** with detailed breakdowns
- **Cross-regional power transmission** data (West-to-East Power Transmission)
- **Reserve requirements** (positive, negative, and frequency regulation)
- **Renewable energy** output (wind, solar, hydro, biomass)

## Dataset Characteristics

| Attribute | Value |
|-----------|-------|
| Time Range | 2025-01-01 to 2026-09-12 |
| Temporal Resolution | 15 minutes |
| Total Records | 55,008 |
| Number of Features | 62 |
| Market Type | Electricity Spot Market |

## Data Desensitization

**Important Notice:** All data in this dataset has undergone **desensitization processing** to protect sensitive information while preserving statistical properties and temporal patterns:

1. **Price Data:** Affine transformation applied (`P_desensitized = P_original × 0.01 + 50.0`)
   - Preserves relative price variations and correlation structures
   - Absolute price levels are masked

2. **Power/Generation Data:** Affine transformation applied (`P_desensitized = P_original × 0.1 + 100.0`)
   - Maintains temporal patterns and load profiles
   - Absolute capacity values are masked

3. **Transmission Channel Data:** Enhanced desensitization with noise addition
   - Different transformation parameters for additional protection
   - Preserves inter-channel correlations

**The dataset is suitable for:**
- ✅ Academic research on electricity price forecasting
- ✅ Machine learning model development and benchmarking
- ✅ Power system analysis studies
- ✅ Educational purposes

**The dataset is NOT suitable for:**
- ❌ Commercial decision-making
- ❌ Grid operational planning
- ❌ Investment decisions

## File Structure

```
electricity-dataset/
├── data/
│   └── spot_market_data.csv           # Main dataset (CSV format)
├── docs/
│   ├── DATA_DICTIONARY.md             # Detailed column descriptions
│   └── METHODOLOGY.md                 # Data processing methodology
├── scripts/
│   └── process_data.py                # Data processing script
├── examples/
│   └── price_forecasting_example.ipynb # Example usage notebook
├── README.md                          # This file
├── LICENSE                            # License information
└── CITATION.cff                       # Citation information
```

## Data Dictionary

### Time Columns
| Column | Type | Description |
|--------|------|-------------|
| `datetime` | datetime | Timestamp (YYYY-MM-DD HH:MM:SS) |
| `hour` | int | Hour of day (0-23) |
| `minute` | int | Minute of hour (0, 15, 30, 45) |
| `day_of_week` | int | Day of week (0=Monday, 6=Sunday) |
| `is_weekend` | int | Weekend indicator (1=Saturday/Sunday, 0=weekday) |
| `month` | int | Month (1-12) |
| `quarter` | int | Quarter (1-4) |

### Price Columns
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `day_ahead_node_price_cny_per_mwh` | float | Desensitized | Day-ahead nodal electricity price |
| `real_time_node_price_cny_per_mwh` | float | Desensitized | Real-time nodal electricity price |
| `day_ahead_settlement_price_cny_per_mwh` | float | Desensitized | Day-ahead settlement price |
| `real_time_settlement_price_cny_per_mwh` | float | Desensitized | Real-time settlement price |

### Forecast Columns (Generation)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `forecast_total_generation_mw` | float | Desensitized | Total generation forecast |
| `forecast_local_wind_mw` | float | Desensitized | Local wind power forecast |
| `forecast_local_solar_mw` | float | Desensitized | Local solar power forecast |
| `forecast_local_thermal_mw` | float | Desensitized | Local thermal power forecast |
| `forecast_local_hydro_mw` | float | Desensitized | Local hydro power forecast |

### Forecast Columns (Reserve)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `forecast_positive_reserve_mw` | float | Desensitized | Positive reserve forecast |
| `forecast_negative_reserve_mw` | float | Desensitized | Negative reserve forecast |
| `forecast_primary_frequency_reserve_mw` | float | Desensitized | Primary frequency reserve forecast |

### Forecast Columns (Other)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `forecast_pumped_storage_output_mw` | float | Desensitized | Pumped storage output forecast |
| `forecast_hydro_with_pumped_storage_total_mw` | float | Desensitized | Total hydro (including pumped storage) forecast |
| `spot_new_energy_forecast_day0_mw` | float | Desensitized | New energy forecast for current day |
| `spot_new_energy_forecast_day1_mw` | float | Desensitized | New energy forecast for next day |
| `spot_new_energy_forecast_day2_mw` | float | Desensitized | New energy forecast for day after next |
| `forecast_system_solar_output_mw` | float | Desensitized | System-wide solar output forecast |
| `forecast_system_wind_output_mw` | float | Desensitized | System-wide wind output forecast |

### Forecast Columns (Load)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `forecast_dispatchable_load_mw` | float | Desensitized | Dispatchable load forecast |
| `forecast_category_a_power_mw` | float | Desensitized | Category A power forecast |
| `forecast_category_b_power_mw` | float | Desensitized | Category B power forecast |
| `forecast_local_power_output_mw` | float | Desensitized | Local power output forecast |
| `forecast_inter_regional_power_mw` | float | Desensitized | Inter-regional power transmission forecast |
| `forecast_cross_border_interconnection_mw` | float | Desensitized | Cross-border interconnection forecast |

### Actual Columns (Generation)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `actual_local_wind_mw` | float | Desensitized | Actual local wind power |
| `actual_local_solar_mw` | float | Desensitized | Actual local solar power |
| `actual_local_thermal_mw` | float | Desensitized | Actual local thermal power |
| `actual_local_hydro_mw` | float | Desensitized | Actual local hydro power |
| `actual_local_biomass_mw` | float | Desensitized | Actual local biomass power |
| `actual_local_other_mw` | float | Desensitized | Actual local other power |
| `actual_total_generation_mw` | float | Desensitized | Actual total generation |
| `actual_system_dispatchable_load_mw` | float | Desensitized | Actual system dispatchable load |
| `actual_new_energy_output_mw` | float | Desensitized | Actual new energy output |
| `actual_hydro_with_pumped_storage_mw` | float | Desensitized | Actual hydro (including pumped storage) |

### Actual Columns (Reserve)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `actual_positive_reserve_mw` | float | Desensitized | Actual positive reserve |
| `actual_negative_reserve_mw` | float | Desensitized | Actual negative reserve |
| `actual_primary_frequency_reserve_mw` | float | Desensitized | Actual primary frequency reserve |

### Actual Columns (Transmission)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `actual_inter_regional_dc_channel_1_mw` | float | Desensitized | Inter-regional DC channel 1 |
| `actual_inter_regional_dc_channel_2_mw` | float | Desensitized | Inter-regional DC channel 2 |
| `actual_inter_regional_total_1_mw` | float | Desensitized | Inter-regional total 1 |
| `actual_inter_regional_dc_channel_3_mw` | float | Desensitized | Inter-regional DC channel 3 |
| `actual_inter_regional_dc_channel_4_mw` | float | Desensitized | Inter-regional DC channel 4 |
| `actual_inter_regional_dc_channel_5_mw` | float | Desensitized | Inter-regional DC channel 5 |
| `actual_inter_regional_hydro_mw` | float | Desensitized | Inter-regional hydro transmission |
| `actual_inter_regional_dc_channel_6_mw` | float | Desensitized | Inter-regional DC channel 6 |
| `actual_inter_regional_dc_channel_7_mw` | float | Desensitized | Inter-regional DC channel 7 |
| `actual_inter_regional_dc_channel_8_mw` | float | Desensitized | Inter-regional DC channel 8 |
| `actual_inter_regional_total_2_mw` | float | Desensitized | Inter-regional total 2 |
| `actual_inter_regional_power_mw` | float | Desensitized | Total inter-regional power |

### Actual Columns (Load)
| Column | Type | Unit | Description |
|--------|------|------|-------------|
| `actual_dispatchable_load_mw` | float | Desensitized | Actual dispatchable load |
| `actual_category_a_power_mw` | float | Desensitized | Actual Category A power |
| `actual_category_b_power_mw` | float | Desensitized | Actual Category B power |
| `actual_local_power_output_mw` | float | Desensitized | Actual local power output |
| `actual_cross_border_interconnection_mw` | float | Desensitized | Actual cross-border interconnection |

## Usage Examples

### Basic Data Loading

```python
import pandas as pd

# Load the dataset
df = pd.read_csv('data/spot_market_data.csv', parse_dates=['datetime'])

# Set datetime as index
df.set_index('datetime', inplace=True)

# Basic statistics
print(df.describe())
```

### Electricity Price Forecasting

```python
from sklearn.model_selection import TimeSeriesSplit
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error
import numpy as np

# Prepare features and target
feature_cols = [col for col in df.columns if col.startswith(('forecast_', 'actual_'))]
target_col = 'real_time_node_price_cny_per_mwh'

X = df[feature_cols]
y = df[target_col]

# Time series cross-validation
tscv = TimeSeriesSplit(n_splits=5)

models = []
scores = []

for train_idx, test_idx in tscv.split(X):
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
    
    model = XGBRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    
    models.append(model)
    scores.append({'RMSE': rmse, 'MAE': mae})
    
print("Cross-validation scores:")
for i, score in enumerate(scores, 1):
    print(f"Fold {i}: RMSE={score['RMSE']:.4f}, MAE={score['MAE']:.4f}")
```

### Temporal Pattern Analysis

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Average price by hour of day
hourly_pattern = df.groupby('hour')['real_time_node_price_cny_per_mwh'].mean()

plt.figure(figsize=(12, 6))
hourly_pattern.plot(marker='o')
plt.title('Average Real-Time Price by Hour of Day')
plt.xlabel('Hour')
plt.ylabel('Price (Desensitized)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('hourly_price_pattern.png', dpi=300)
plt.show()
```

## Research Applications

This dataset is suitable for:

1. **Electricity Price Forecasting**
   - Day-ahead and real-time price prediction
   - Multi-step ahead forecasting
   - Probabilistic price forecasting

2. **Load Forecasting**
   - Short-term load forecasting
   - Peak load prediction
   - Demand response analysis

3. **Renewable Energy Integration**
   - Wind/solar output forecasting
   - Renewable energy impact on prices
   - Curtailment analysis

4. **Market Analysis**
   - Price volatility analysis
   - Market power detection
   - Congestion management

5. **Machine Learning Benchmarking**
   - Time series forecasting models
   - Deep learning architectures
   - Feature engineering studies

## Data Quality

- **Missing Values:** Handled using forward fill and backward fill
- **Outliers:** Preserved (may represent real market phenomena)
- **Temporal Coverage:** Continuous 15-minute intervals
- **Data Consistency:** Validated across forecast and actual pairs

## Limitations

1. **Desensitized Data:** Absolute values are transformed; use for relative analysis only
2. **Temporal Coverage:** Approximately 21 months of data
3. **Market Specificity:** Reflects specific electricity spot market rules (as of 2025-2026)

## Citation

If you use this dataset in your research, please cite:

```bibtex
@dataset{spot_market_2026,
  author    = {Electricity Market Research Group},
  title     = {Regional Electricity Spot Market Dataset (2025-2026)},
  year      = {2026},
  publisher = {GitHub},
  journal   = {GitHub repository},
  howpublished = {\url{https://github.com/yourusername/electricity-dataset}},
  note      = {Desensitized electricity spot market data for research purposes}
}
```

## License

This dataset is released for **academic and research purposes only**. See [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

For questions or issues, please open an issue on GitHub or contact [your.email@example.com].

## Acknowledgments

- Data source: Regional Electricity Spot Market
- Desensitization methodology: Custom affine transformation with noise addition
- Built with: Python 3.x, Pandas, NumPy

## Version History

- **v1.0.0** (2026-12-14): Initial release
  - 55,008 records from January 2025 to September 2026
  - 62 features including prices, forecasts, and actuals
  - Desensitized for public release

## Related Datasets

- [ETDataset](https://github.com/zhouhaoyi/ETDataset) - Electricity Transformer Temperature Dataset
- [EPF (Electricity Price Forecasting)](https://github.com/topics/electricity-price-forecasting) - Related research projects

---

**Disclaimer:** This dataset has been desensitized for privacy and security reasons. While statistical properties and temporal patterns are preserved, absolute values have been transformed. Users should not attempt to reverse-engineer the original values or use this data for operational purposes.