"""
Generate all figures for Scientific Data paper
Run on remote server with matplotlib/seaborn installed
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
from datetime import timedelta
import os
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['axes.labelsize'] = 11

# Paths
DATA_FILE = '/home/liubin/scientificData/data/spot_market_data.csv'
OUTPUT_DIR = '/home/liubin/scientificData/paper/figures'
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Loading data...")
df = pd.read_csv(DATA_FILE, parse_dates=['datetime'])
df.set_index('datetime', inplace=True)
print(f"Dataset shape: {df.shape}")
print(f"Date range: {df.index.min()} to {df.index.max()}")

# ============================================================================
# Figure 1: Dataset Overview
# ============================================================================
print("\n[1/8] Generating Figure 1: Dataset Overview...")

fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(3, 2, hspace=0.4, wspace=0.3)

# Panel A: Timeline coverage
ax1 = fig.add_subplot(gs[0, :])
timeline_start = df.index.min()
timeline_end = df.index.max()
ax1.hlines(0, timeline_start, timeline_end, colors='steelblue', linewidth=3)
ax1.text(timeline_start, 0.08, str(timeline_start.date()), ha='left', fontsize=10)
ax1.text(timeline_end, 0.08, str(timeline_end.date()), ha='right', fontsize=10)
ax1.text(timeline_start + (timeline_end - timeline_start)/2, -0.12, '21 Months Continuous Coverage', 
         ha='center', fontsize=13, fontweight='bold')
ax1.set_xlim(timeline_start - timedelta(days=30), timeline_end + timedelta(days=30))
ax1.set_ylim(-0.2, 0.2)
ax1.axis('off')
ax1.set_title('A. Temporal Coverage', fontsize=13, fontweight='bold', loc='left')

# Panel B: Feature categories
ax2 = fig.add_subplot(gs[1, 0])
categories = ['Time\n(7)', 'Price\n(4)', 'Gen Forecast\n(21)', 'Gen Actual\n(26)', 'Meta\n(4)']
sizes = [7, 4, 21, 26, 4]
colors_pie = ['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0']
wedges, texts, autotexts = ax2.pie(sizes, labels=categories, autopct='%1.1f%%', 
                                    colors=colors_pie, startangle=90, pctdistance=0.85)
ax2.set_title('B. Feature Categories (62 total)', fontsize=13, fontweight='bold')

# Panel C: Key metrics bar
ax3 = fig.add_subplot(gs[1, 1])
metrics = ['Records\n(×1000)', 'Features', 'Days\nCoverage']
values = [55.0, 62, 620]
bars = ax3.barh(metrics, values, color=['#2ecc71', '#3498db', '#e67e22'], alpha=0.8, height=0.5)
for bar, val in zip(bars, values):
    ax3.text(val + 1, bar.get_y() + bar.get_height()/2, f'{val}', 
             va='center', fontweight='bold', fontsize=11)
ax3.set_title('C. Dataset Scale', fontsize=13, fontweight='bold')
ax3.set_xlim(0, 75)

# Panel D: Price statistics
ax4 = fig.add_subplot(gs[2, :])
price_sample = df.loc['2025-03-01':'2025-03-31']
ax4.plot(price_sample.index, price_sample['day_ahead_node_price_cny_per_mwh'], 
         label='Day-Ahead Price', linewidth=0.8, color='#e74c3c', alpha=0.8)
ax4.plot(price_sample.index, price_sample['real_time_node_price_cny_per_mwh'], 
         label='Real-Time Price', linewidth=0.8, color='#3498db', alpha=0.8)
ax4.set_xlabel('Date')
ax4.set_ylabel('Price (Desensitized)')
ax4.set_title('D. Sample Price Time Series (March 2025)', fontsize=13, fontweight='bold', loc='left')
ax4.legend(loc='best')
ax4.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))

plt.suptitle('Regional Electricity Spot Market Dataset - Overview', 
             fontsize=15, fontweight='bold', y=0.98)
plt.savefig(f'{OUTPUT_DIR}/fig1_dataset_overview.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig1_dataset_overview.png")

# ============================================================================
# Figure 2: Price Time Series
# ============================================================================
print("[2/8] Generating Figure 2: Price Time Series...")

fig, axes = plt.subplots(3, 1, figsize=(16, 10))

# Full time series
axes[0].plot(df.index, df['day_ahead_node_price_cny_per_mwh'], 
             label='Day-Ahead Nodal Price', linewidth=0.3, alpha=0.7, color='#e74c3c')
axes[0].plot(df.index, df['real_time_node_price_cny_per_mwh'], 
             label='Real-Time Nodal Price', linewidth=0.3, alpha=0.7, color='#3498db')
axes[0].set_ylabel('Price (Desensitized)')
axes[0].set_title('Nodal Electricity Prices - Full 21-Month Record', fontweight='bold')
axes[0].legend(loc='best')

# One month
month_data = df.loc['2025-06-01':'2025-06-30']
axes[1].plot(month_data.index, month_data['day_ahead_node_price_cny_per_mwh'], 
             label='Day-Ahead', linewidth=1, color='#e74c3c')
axes[1].plot(month_data.index, month_data['real_time_node_price_cny_per_mwh'], 
             label='Real-Time', linewidth=1, color='#3498db', alpha=0.8)
axes[1].set_ylabel('Price (Desensitized)')
axes[1].set_title('Zoomed: June 2025 (Daily and Intraday Patterns)', fontweight='bold')
axes[1].legend(loc='best')
axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))

# One day
day_data = df.loc['2025-06-15':'2025-06-15 23:45:00']
axes[2].plot(day_data.index, day_data['day_ahead_node_price_cny_per_mwh'], 
             'o-', label='Day-Ahead', markersize=3, color='#e74c3c')
axes[2].plot(day_data.index, day_data['real_time_node_price_cny_per_mwh'], 
             's-', label='Real-Time', markersize=3, color='#3498db', alpha=0.8)
axes[2].set_xlabel('Time')
axes[2].set_ylabel('Price (Desensitized)')
axes[2].set_title('Zoomed: Single Day (2025-06-15, 15-min Resolution)', fontweight='bold')
axes[2].legend(loc='best')
axes[2].xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))

plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig2_price_timeseries.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig2_price_timeseries.png")

# ============================================================================
# Figure 3: Generation Mix
# ============================================================================
print("[3/8] Generating Figure 3: Generation Mix...")

fig, axes = plt.subplots(2, 1, figsize=(16, 10))

# Daily average stacked area
daily_gen = df[['actual_local_wind_mw', 'actual_local_solar_mw', 
                'actual_local_hydro_mw', 'actual_local_thermal_mw']].resample('D').mean()
daily_gen.columns = ['Wind', 'Solar', 'Hydro', 'Thermal']

colors_gen = ['#2ecc71', '#f39c12', '#3498db', '#e74c3c']
axes[0].stackplot(daily_gen.index, daily_gen.values.T, 
                  labels=daily_gen.columns, alpha=0.8, colors=colors_gen)
axes[0].set_ylabel('Avg Generation (Desensitized MW)')
axes[0].set_title('Generation Mix Over Time (Daily Average)', fontweight='bold')
axes[0].legend(loc='upper left')

# One week detail
week_gen = df[['actual_local_wind_mw', 'actual_local_solar_mw', 
               'actual_local_hydro_mw', 'actual_local_thermal_mw']].loc['2025-06-01':'2025-06-08']
week_gen.columns = ['Wind', 'Solar', 'Hydro', 'Thermal']
axes[1].stackplot(week_gen.index, week_gen.values.T, 
                  labels=week_gen.columns, alpha=0.8, colors=colors_gen)
axes[1].set_xlabel('Date')
axes[1].set_ylabel('Generation (Desensitized MW)')
axes[1].set_title('Generation Mix Detail (One Week: June 2025)', fontweight='bold')
axes[1].legend(loc='upper left')
axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))

plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig3_generation_mix.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig3_generation_mix.png")

# ============================================================================
# Figure 4: Correlation Heatmap
# ============================================================================
print("[4/8] Generating Figure 4: Correlation Heatmap...")

key_features = [
    'real_time_node_price_cny_per_mwh',
    'day_ahead_node_price_cny_per_mwh',
    'actual_dispatchable_load_mw',
    'actual_total_generation_mw',
    'actual_new_energy_output_mw',
    'actual_local_wind_mw',
    'actual_local_solar_mw',
    'actual_local_thermal_mw',
    'actual_local_hydro_mw',
    'actual_inter_regional_power_mw'
]

label_map = {
    'real_time_node_price_cny_per_mwh': 'RT Price',
    'day_ahead_node_price_cny_per_mwh': 'DA Price',
    'actual_dispatchable_load_mw': 'Dispatch.\nLoad',
    'actual_total_generation_mw': 'Total\nGeneration',
    'actual_new_energy_output_mw': 'New\nEnergy',
    'actual_local_wind_mw': 'Wind',
    'actual_local_solar_mw': 'Solar',
    'actual_local_thermal_mw': 'Thermal',
    'actual_local_hydro_mw': 'Hydro',
    'actual_inter_regional_power_mw': 'Inter-\nReg. Power'
}

correlation_matrix = df[key_features].corr()
correlation_matrix.columns = [label_map[c] for c in key_features]
correlation_matrix.index = [label_map[c] for c in key_features]

plt.figure(figsize=(11, 9))
sns.heatmap(correlation_matrix, annot=True, fmt='.3f', cmap='RdBu_r', 
            center=0, square=True, linewidths=0.5, 
            cbar_kws={"shrink": 0.8, "label": "Pearson Correlation"},
            annot_kws={'size': 9})
plt.title('Correlation Matrix of Key Features', fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig4_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig4_correlation_heatmap.png")

# ============================================================================
# Figure 5: Load Duration Curve
# ============================================================================
print("[5/8] Generating Figure 5: Load Duration Curve...")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Full period
load_sorted = np.sort(df['actual_dispatchable_load_mw'].values)[::-1]
duration_hours = np.arange(1, len(load_sorted) + 1) / 4  # 15-min intervals to hours
axes[0].plot(duration_hours, load_sorted, linewidth=1.5, color='#e74c3c')
axes[0].set_xlabel('Duration (hours)')
axes[0].set_ylabel('Load (Desensitized MW)')
axes[0].set_title('Load Duration Curve (Full Period)', fontweight='bold')
axes[0].fill_between(duration_hours, load_sorted, alpha=0.2, color='#e74c3c')
axes[0].set_xlim(0, duration_hours[-1])

# By season
seasons_map = {12:'Winter', 1:'Winter', 2:'Winter', 3:'Spring', 4:'Spring', 5:'Spring',
               6:'Summer', 7:'Summer', 8:'Summer', 9:'Fall', 10:'Fall', 11:'Fall'}
df_temp = df.copy()
df_temp['season'] = df_temp.index.month.map(seasons_map)
colors_season = {'Winter': '#3498db', 'Spring': '#2ecc71', 'Summer': '#e74c3c', 'Fall': '#f39c12'}

for season in ['Winter', 'Spring', 'Summer', 'Fall']:
    season_data = df_temp[df_temp['season'] == season]['actual_dispatchable_load_mw'].values
    season_sorted = np.sort(season_data)[::-1]
    dur = np.arange(1, len(season_sorted) + 1) / 4
    axes[1].plot(dur, season_sorted, linewidth=1.5, label=season, color=colors_season[season], alpha=0.8)

axes[1].set_xlabel('Duration (hours)')
axes[1].set_ylabel('Load (Desensitized MW)')
axes[1].set_title('Load Duration Curve by Season', fontweight='bold')
axes[1].legend(loc='best')

plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig5_load_duration_curve.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig5_load_duration_curve.png")

# ============================================================================
# Figure 6: Desensitization Verification
# ============================================================================
print("[6/8] Generating Figure 6: Desensitization Verification...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Price distribution
axes[0, 0].hist(df['real_time_node_price_cny_per_mwh'], bins=60, edgecolor='black', 
                alpha=0.7, color='#3498db', density=True)
axes[0, 0].axvline(df['real_time_node_price_cny_per_mwh'].mean(), color='red', 
                    linestyle='--', linewidth=2, label=f"Mean={df['real_time_node_price_cny_per_mwh'].mean():.2f}")
axes[0, 0].set_xlabel('Real-Time Price (Desensitized)')
axes[0, 0].set_ylabel('Density')
axes[0, 0].set_title('Price Distribution', fontweight='bold')
axes[0, 0].legend()

# DA vs RT scatter
sample_idx = np.random.choice(len(df), 5000, replace=False)
axes[0, 1].scatter(df['day_ahead_node_price_cny_per_mwh'].iloc[sample_idx], 
                   df['real_time_node_price_cny_per_mwh'].iloc[sample_idx], 
                   alpha=0.2, s=2, color='#9b59b6')
corr_val = df['day_ahead_node_price_cny_per_mwh'].corr(df['real_time_node_price_cny_per_mwh'])
axes[0, 1].set_xlabel('Day-Ahead Price')
axes[0, 1].set_ylabel('Real-Time Price')
axes[0, 1].set_title(f'DA vs RT Price (r={corr_val:.4f})', fontweight='bold')

# Autocorrelation
def autocorr(x, nlags=96):
    x_c = x - np.mean(x)
    var = np.var(x)
    return np.array([np.mean(x_c[:len(x_c)-lag] * x_c[lag:]) / var for lag in range(nlags+1)])

autocorr_vals = autocorr(df['real_time_node_price_cny_per_mwh'].values[:10000], nlags=96)
axes[1, 0].bar(range(len(autocorr_vals)), autocorr_vals, alpha=0.7, color='#2ecc71', width=0.8)
axes[1, 0].set_xlabel('Lag (15-min intervals)')
axes[1, 0].set_ylabel('Autocorrelation')
axes[1, 0].set_title('Price Autocorrelation (24h)', fontweight='bold')
axes[1, 0].set_xlim(-1, 97)

# Rolling volatility
rolling_vol = df['real_time_node_price_cny_per_mwh'].rolling(window=96).std()
axes[1, 1].plot(rolling_vol.index, rolling_vol.values, linewidth=0.5, color='#e67e22')
axes[1, 1].set_xlabel('Date')
axes[1, 1].set_ylabel('Rolling Std (24h)')
axes[1, 1].set_title('Price Volatility Over Time', fontweight='bold')

plt.suptitle('Statistical Properties of Desensitized Data', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig6_desensitization_verification.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig6_desensitization_verification.png")

# ============================================================================
# Figure 7: Baseline Model Performance
# ============================================================================
print("[7/8] Generating Figure 7: Baseline Model Performance...")

from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler

# Prepare features
target_col = 'real_time_node_price_cny_per_mwh'
feature_cols = [col for col in df.columns if col.startswith(('forecast_', 'actual_')) and 'price' not in col]
# Ensure numeric, drop columns that are entirely NaN, then fill remaining NaN with 0
df_model = df[[target_col] + feature_cols].copy()
df_model = df_model.apply(pd.to_numeric, errors='coerce')
# Drop columns that are all NaN
nan_cols = [c for c in df_model.columns if df_model[c].isna().all()]
if nan_cols:
    print(f"  Dropping {len(nan_cols)} all-NaN columns: {nan_cols[:5]}...")
    df_model = df_model.drop(columns=nan_cols)
    feature_cols = [c for c in feature_cols if c not in nan_cols]
# Fill remaining NaN with 0
df_model = df_model.fillna(0)
print(f"  Model dataset shape: {df_model.shape}, features: {len(feature_cols)}")

# Time-based split
train_size = int(len(df_model) * 0.8)
X_train = df_model[feature_cols].iloc[:train_size].values
y_train = df_model[target_col].iloc[:train_size].values
X_test = df_model[feature_cols].iloc[train_size:].values
y_test = df_model[target_col].iloc[train_size:].values

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# Models
results = []

# Persistence
y_pred_p = np.roll(y_test, 96); y_pred_p[:96] = y_test[:96]
results.append({'Model': 'Persistence', 
                'RMSE': np.sqrt(mean_squared_error(y_test, y_pred_p)),
                'MAE': mean_absolute_error(y_test, y_pred_p),
                'R2': r2_score(y_test, y_pred_p)})

# Linear Regression
lr = LinearRegression().fit(X_train_s, y_train)
y_pred_lr = lr.predict(X_test_s)
results.append({'Model': 'Linear Regression',
                'RMSE': np.sqrt(mean_squared_error(y_test, y_pred_lr)),
                'MAE': mean_absolute_error(y_test, y_pred_lr),
                'R2': r2_score(y_test, y_pred_lr)})

# Ridge
ridge = Ridge(alpha=1.0).fit(X_train_s, y_train)
y_pred_r = ridge.predict(X_test_s)
results.append({'Model': 'Ridge Regression',
                'RMSE': np.sqrt(mean_squared_error(y_test, y_pred_r)),
                'MAE': mean_absolute_error(y_test, y_pred_r),
                'R2': r2_score(y_test, y_pred_r)})

# Random Forest
rf = RandomForestRegressor(n_estimators=100, max_depth=20, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
results.append({'Model': 'Random Forest',
                'RMSE': np.sqrt(mean_squared_error(y_test, y_pred_rf)),
                'MAE': mean_absolute_error(y_test, y_pred_rf),
                'R2': r2_score(y_test, y_pred_rf)})

# Gradient Boosting
gb = GradientBoostingRegressor(n_estimators=100, max_depth=5, random_state=42)
gb.fit(X_train, y_train)
y_pred_gb = gb.predict(X_test)
results.append({'Model': 'Gradient Boosting',
                'RMSE': np.sqrt(mean_squared_error(y_test, y_pred_gb)),
                'MAE': mean_absolute_error(y_test, y_pred_gb),
                'R2': r2_score(y_test, y_pred_gb)})

results_df = pd.DataFrame(results)
results_df.to_csv('/home/liubin/scientificData/paper/baseline_model_results.csv', index=False)
print(f"  Results:\n{results_df.to_string(index=False)}")

# Plot
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
model_names = results_df['Model'].values

bars1 = axes[0].bar(model_names, results_df['RMSE'], alpha=0.8, color='#e74c3c')
axes[0].set_ylabel('RMSE (Desensitized)')
axes[0].set_title('Model RMSE Comparison', fontweight='bold')
axes[0].tick_params(axis='x', rotation=30)
for bar in bars1:
    axes[0].text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.01,
                 f'{bar.get_height():.3f}', ha='center', fontsize=9)

bars2 = axes[1].bar(model_names, results_df['R2'], alpha=0.8, color='#2ecc71')
axes[1].axhline(y=0, color='black', linewidth=0.5)
axes[1].set_ylabel('R-squared')
axes[1].set_title('Model R-squared Comparison', fontweight='bold')
axes[1].tick_params(axis='x', rotation=30)
for bar in bars2:
    axes[1].text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.005,
                 f'{bar.get_height():.4f}', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig7_baseline_model_performance.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig7_baseline_model_performance.png")

# ============================================================================
# Figure 8: Renewable Energy Impact on Prices
# ============================================================================
print("[8/8] Generating Figure 8: Renewable Energy Impact...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Calculate renewable penetration
df_calc = df.copy()
df_calc['renewable_output'] = df_calc['actual_local_wind_mw'] + df_calc['actual_local_solar_mw']
df_calc['renewable_penetration'] = (df_calc['renewable_output'] / df_calc['actual_total_generation_mw']) * 100

# Top-left: Scatter
sample = df_calc.sample(3000, random_state=42)
axes[0, 0].scatter(sample['renewable_penetration'], sample['real_time_node_price_cny_per_mwh'], 
                   alpha=0.2, s=3, color='#27ae60')
# Trend line
mask = df_calc['renewable_penetration'].notna() & np.isfinite(df_calc['renewable_penetration'])
z = np.polyfit(df_calc.loc[mask, 'renewable_penetration'], df_calc.loc[mask, 'real_time_node_price_cny_per_mwh'], 1)
x_line = np.linspace(df_calc['renewable_penetration'].min(), df_calc['renewable_penetration'].max(), 100)
axes[0, 0].plot(x_line, np.polyval(z, x_line), 'r--', linewidth=2, label=f'Slope={z[0]:.4f}')
axes[0, 0].set_xlabel('Renewable Penetration (%)')
axes[0, 0].set_ylabel('Real-Time Price (Desensitized)')
axes[0, 0].set_title('Renewable Penetration vs. Price', fontweight='bold')
axes[0, 0].legend()

# Top-right: Time series overlay
sample_period = df_calc.loc['2025-06-01':'2025-08-31']
ax_twin = axes[0, 1].twinx()
axes[0, 1].plot(sample_period.index, sample_period['renewable_penetration'], 
               color='#27ae60', linewidth=0.8, label='Renewable %')
ax_twin.plot(sample_period.index, sample_period['real_time_node_price_cny_per_mwh'], 
            color='#e74c3c', linewidth=0.5, alpha=0.6, label='Price')
axes[0, 1].set_ylabel('Renewable Penetration (%)', color='#27ae60')
ax_twin.set_ylabel('Price (Desensitized)', color='#e74c3c')
axes[0, 1].set_title('Renewable & Price (Summer 2025)', fontweight='bold')
axes[0, 1].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))

# Bottom-left: Box plot by penetration level
df_calc['pen_level'] = pd.cut(df_calc['renewable_penetration'], 
                               bins=[0, 5, 10, 15, 20, 100], 
                               labels=['0-5%', '5-10%', '10-15%', '15-20%', '>20%'])
box_data = [df_calc[df_calc['pen_level'] == level]['real_time_node_price_cny_per_mwh'].values 
            for level in ['0-5%', '5-10%', '10-15%', '15-20%', '>20%']]
bp = axes[1, 0].boxplot(box_data, labels=['0-5%', '5-10%', '10-15%', '15-20%', '>20%'],
                          patch_artist=True, showfliers=False)
for patch in bp['boxes']:
    patch.set_facecolor('#27ae60')
    patch.set_alpha(0.6)
axes[1, 0].set_xlabel('Renewable Penetration Level')
axes[1, 0].set_ylabel('Price (Desensitized)')
axes[1, 0].set_title('Price by Renewable Penetration', fontweight='bold')

# Bottom-right: Hourly patterns
hourly_renew = df_calc.groupby('hour')['renewable_penetration'].mean()
hourly_price = df_calc.groupby('hour')['real_time_node_price_cny_per_mwh'].mean()

ax_hr = axes[1, 1].twinx()
axes[1, 1].plot(hourly_renew.index, hourly_renew.values, 'o-', color='#27ae60', 
                linewidth=2, markersize=5, label='Renewable %')
ax_hr.plot(hourly_price.index, hourly_price.values, 's-', color='#e74c3c', 
           linewidth=2, markersize=5, label='Price')
axes[1, 1].set_xlabel('Hour of Day')
axes[1, 1].set_ylabel('Renewable Penetration (%)', color='#27ae60')
ax_hr.set_ylabel('Price (Desensitized)', color='#e74c3c')
axes[1, 1].set_title('Hourly Patterns: Renewable & Price', fontweight='bold')
axes[1, 1].set_xticks(range(0, 24, 3))

plt.suptitle('Renewable Energy Impact on Electricity Prices', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/fig8_renewable_energy_impact.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] fig8_renewable_energy_impact.png")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "="*60)
print("ALL FIGURES GENERATED SUCCESSFULLY!")
print("="*60)
print(f"\nOutput: {OUTPUT_DIR}")
for f in sorted(os.listdir(OUTPUT_DIR)):
    size_kb = os.path.getsize(f'{OUTPUT_DIR}/{f}') / 1024
    print(f"  {f} ({size_kb:.0f} KB)")
print("\nBaseline results:")
print(results_df.to_string(index=False))