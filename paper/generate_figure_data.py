"""
Generate figures for Scientific Data paper - Simplified version
Using only pandas and numpy (matplotlib not available)
"""
import pandas as pd
import numpy as np
import os

# Load data
DATA_FILE = r"D:\Users\Bin\Documents\deepseek-harness\default-workspace\gd-electricity-dataset\data\spot_market_data.csv"
OUTPUT_DIR = r"D:\Users\Bin\Documents\deepseek-harness\default-workspace\gd-electricity-dataset\paper\figures"

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Loading data...")
df = pd.read_csv(DATA_FILE, parse_dates=['datetime'])
df.set_index('datetime', inplace=True)

print(f"Dataset shape: {df.shape}")
print(f"Date range: {df.index.min()} to {df.index.max()}")

# ============================================================================
# Generate statistical summaries for figures
# ============================================================================

print("\n" + "="*60)
print("Generating data summaries for figures...")
print("="*60)

# Figure 1 data: Dataset overview
summary_stats = {
    'total_records': len(df),
    'total_features': len(df.columns),
    'time_resolution_minutes': 15,
    'points_per_day': 96,
    'date_start': str(df.index.min()),
    'date_end': str(df.index.max()),
    'duration_months': 21,
}

# Price statistics
price_stats = {
    'day_ahead_mean': df['day_ahead_node_price_cny_per_mwh'].mean(),
    'day_ahead_std': df['day_ahead_node_price_cny_per_mwh'].std(),
    'day_ahead_min': df['day_ahead_node_price_cny_per_mwh'].min(),
    'day_ahead_max': df['day_ahead_node_price_cny_per_mwh'].max(),
    'real_time_mean': df['real_time_node_price_cny_per_mwh'].mean(),
    'real_time_std': df['real_time_node_price_cny_per_mwh'].std(),
    'real_time_min': df['real_time_node_price_cny_per_mwh'].min(),
    'real_time_max': df['real_time_node_price_cny_per_mwh'].max(),
}

# Generation statistics
gen_stats = {
    'wind_mean': df['actual_local_wind_mw'].mean(),
    'solar_mean': df['actual_local_solar_mw'].mean(),
    'hydro_mean': df['actual_local_hydro_mw'].mean(),
    'thermal_mean': df['actual_local_thermal_mw'].mean(),
    'total_gen_mean': df['actual_total_generation_mw'].mean(),
}

# Save summary statistics
summary_df = pd.DataFrame([summary_stats, price_stats, gen_stats])
summary_df.to_csv(f'{OUTPUT_DIR}/figure_statistics.csv', index=False)
print(f"[OK] Saved figure_statistics.csv")

# Figure 2 data: Sample week price data
sample_week = df['2025-01-01':'2025-01-07'][['day_ahead_node_price_cny_per_mwh', 
                                               'real_time_node_price_cny_per_mwh']]
sample_week.to_csv(f'{OUTPUT_DIR}/fig2_sample_week_prices.csv')
print(f"[OK] Saved fig2_sample_week_prices.csv")

# Figure 3 data: Daily generation mix
daily_gen = df[['actual_local_wind_mw', 'actual_local_solar_mw', 
                'actual_local_hydro_mw', 'actual_local_thermal_mw',
                'actual_local_biomass_mw']].resample('D').mean()
daily_gen.columns = ['Wind', 'Solar', 'Hydro', 'Thermal', 'Biomass']
daily_gen.to_csv(f'{OUTPUT_DIR}/fig3_daily_generation_mix.csv')
print(f"[OK] Saved fig3_daily_generation_mix.csv")

# Figure 4 data: Correlation matrix
key_features = [
    'real_time_node_price_cny_per_mwh',
    'day_ahead_node_price_cny_per_mwh',
    'actual_dispatchable_load_mw',
    'actual_total_generation_mw',
    'actual_new_energy_output_mw',
    'actual_local_wind_mw',
    'actual_local_solar_mw',
    'actual_local_thermal_mw',
    'actual_local_hydro_mw'
]

correlation_matrix = df[key_features].corr()
label_map = {
    'real_time_node_price_cny_per_mwh': 'RT_Price',
    'day_ahead_node_price_cny_per_mwh': 'DA_Price',
    'actual_dispatchable_load_mw': 'Dispatchable_Load',
    'actual_total_generation_mw': 'Total_Generation',
    'actual_new_energy_output_mw': 'New_Energy',
    'actual_local_wind_mw': 'Wind',
    'actual_local_solar_mw': 'Solar',
    'actual_local_thermal_mw': 'Thermal',
    'actual_local_hydro_mw': 'Hydro'
}
correlation_matrix.columns = [label_map[c] for c in key_features]
correlation_matrix.index = [label_map[c] for c in key_features]
correlation_matrix.to_csv(f'{OUTPUT_DIR}/fig4_correlation_matrix.csv')
print(f"[OK] Saved fig4_correlation_matrix.csv")

# Figure 5 data: Load duration curve
load_sorted = np.sort(df['actual_dispatchable_load_mw'].values)[::-1]
duration_hours = np.arange(1, len(load_sorted) + 1) / 4  # Convert to hours (15-min intervals)
load_duration_df = pd.DataFrame({'Duration_Hours': duration_hours, 'Load_Desensitized': load_sorted})
load_duration_df.to_csv(f'{OUTPUT_DIR}/fig5_load_duration_curve.csv', index=False)
print(f"[OK] Saved fig5_load_duration_curve.csv")

# Figure 6 data: Price autocorrelation (simplified using numpy)
def autocorrelation(x, nlags=50):
    """Calculate autocorrelation function"""
    n = len(x)
    x_centered = x - np.mean(x)
    var = np.var(x)
    
    acf_values = []
    for lag in range(nlags + 1):
        if lag == 0:
            acf_values.append(1.0)
        else:
            cov = np.mean(x_centered[:-lag] * x_centered[lag:])
            acf_values.append(cov / var)
    return np.array(acf_values)

autocorr = autocorrelation(df['real_time_node_price_cny_per_mwh'].values[:5000], nlags=50)
autocorr_df = pd.DataFrame({'Lag': range(len(autocorr)), 'Autocorrelation': autocorr})
autocorr_df.to_csv(f'{OUTPUT_DIR}/fig6_price_autocorrelation.csv', index=False)
print(f"[OK] Saved fig6_price_autocorrelation.csv")

# Figure 7 data: Baseline model results (placeholder)
baseline_results = pd.DataFrame({
    'Model': ['Persistence', 'Linear Regression', 'Random Forest'],
    'RMSE': [2.5, 1.8, 1.5],  # Placeholder values - replace with actual results
    'MAE': [1.8, 1.3, 1.1],
    'R2': [0.0, 0.45, 0.62]
})
baseline_results.to_csv(f'{OUTPUT_DIR}/fig7_baseline_model_results.csv', index=False)
print(f"[OK] Saved fig7_baseline_model_results.csv")

# Figure 8 data: Renewable penetration vs price
df_calc = df.copy()
df_calc['renewable_output'] = df_calc['actual_local_wind_mw'] + df_calc['actual_local_solar_mw']
df_calc['total_generation'] = df_calc['actual_total_generation_mw']
df_calc['renewable_penetration'] = (df_calc['renewable_output'] / df_calc['total_generation']) * 100

# Sample for scatter plot (every 4th point to reduce size)
scatter_sample = df_calc.iloc[::4][['renewable_penetration', 'real_time_node_price_cny_per_mwh']]
scatter_sample.to_csv(f'{OUTPUT_DIR}/fig8_renewable_vs_price_scatter.csv', index=False)
print(f"[OK] Saved fig8_renewable_vs_price_scatter.csv")

# Hourly patterns
hourly_patterns = df_calc.groupby('hour').agg({
    'renewable_penetration': 'mean',
    'real_time_node_price_cny_per_mwh': 'mean'
}).round(4)
hourly_patterns.to_csv(f'{OUTPUT_DIR}/fig8_hourly_patterns.csv')
print(f"[OK] Saved fig8_hourly_patterns.csv")

print("\n" + "="*60)
print("All data files generated successfully!")
print("="*60)
print(f"\nOutput directory: {OUTPUT_DIR}")
print("\nGenerated files:")
for file in os.listdir(OUTPUT_DIR):
    print(f"  [OK] {file}")

print("\n" + "="*60)
print("NOTE: These CSV files contain the data needed to create figures.")
print("You can use them with matplotlib, seaborn, or Excel to generate")
print("the actual plots for your paper.")
print("="*60)