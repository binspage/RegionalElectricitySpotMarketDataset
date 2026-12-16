"""
Run baseline models for electricity price forecasting
To demonstrate dataset utility for Scientific Data paper
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Load data
DATA_FILE = r"D:\Users\Bin\Documents\deepseek-harness\default-workspace\gd-electricity-dataset\data\spot_market_data.csv"
OUTPUT_DIR = r"D:\Users\Bin\Documents\deepseek-harness\default-workspace\gd-electricity-dataset\paper"

print("="*70)
print("Baseline Model Experiments for Electricity Price Forecasting")
print("="*70)

# Load and prepare data
print("\n[1/6] Loading and preparing data...")
df = pd.read_csv(DATA_FILE, parse_dates=['datetime'])
df.set_index('datetime', inplace=True)

# Define target and features
target_col = 'real_time_node_price_cny_per_mwh'
feature_cols = [col for col in df.columns if col.startswith(('forecast_', 'actual_')) and 'price' not in col]

print(f"  - Target: {target_col}")
print(f"  - Number of features: {len(feature_cols)}")
print(f"  - Dataset shape: {df.shape}")

# Remove rows with NaN in target or features
df_model = df[[target_col] + feature_cols].dropna()
print(f"  - After removing NaN: {df_model.shape}")

# Time-based train-test split (80-20)
train_size = int(len(df_model) * 0.8)
train_data = df_model.iloc[:train_size]
test_data = df_model.iloc[train_size:]

X_train = train_data[feature_cols].values
y_train = train_data[target_col].values
X_test = test_data[feature_cols].values
y_test = test_data[target_col].values

print(f"  - Train size: {len(train_data)}")
print(f"  - Test size: {len(test_data)}")

# ============================================================================
# Model 1: Persistence (Baseline)
# ============================================================================
print("\n[2/6] Training Persistence model...")
y_pred_persistence = np.roll(y_test, 96)  # 1 day lag
y_pred_persistence[:96] = y_test[:96]  # Handle wrap-around

rmse_persistence = np.sqrt(mean_squared_error(y_test, y_pred_persistence))
mae_persistence = mean_absolute_error(y_test, y_pred_persistence)
r2_persistence = r2_score(y_test, y_pred_persistence)

print(f"  - RMSE: {rmse_persistence:.4f}")
print(f"  - MAE:  {mae_persistence:.4f}")
print(f"  - R²:   {r2_persistence:.4f}")

# ============================================================================
# Model 2: Linear Regression
# ============================================================================
print("\n[3/6] Training Linear Regression model...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

lr_model = LinearRegression()
lr_model.fit(X_train_scaled, y_train)
y_pred_lr = lr_model.predict(X_test_scaled)

rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
mae_lr = mean_absolute_error(y_test, y_pred_lr)
r2_lr = r2_score(y_test, y_pred_lr)

print(f"  - RMSE: {rmse_lr:.4f}")
print(f"  - MAE:  {mae_lr:.4f}")
print(f"  - R²:   {r2_lr:.4f}")

# ============================================================================
# Model 3: Ridge Regression
# ============================================================================
print("\n[4/6] Training Ridge Regression model...")
ridge_model = Ridge(alpha=1.0, random_state=42)
ridge_model.fit(X_train_scaled, y_train)
y_pred_ridge = ridge_model.predict(X_test_scaled)

rmse_ridge = np.sqrt(mean_squared_error(y_test, y_pred_ridge))
mae_ridge = mean_absolute_error(y_test, y_pred_ridge)
r2_ridge = r2_score(y_test, y_pred_ridge)

print(f"  - RMSE: {rmse_ridge:.4f}")
print(f"  - MAE:  {mae_ridge:.4f}")
print(f"  - R²:   {r2_ridge:.4f}")

# ============================================================================
# Model 4: Random Forest
# ============================================================================
print("\n[5/6] Training Random Forest model...")
rf_model = RandomForestRegressor(n_estimators=100, max_depth=20, random_state=42, n_jobs=-1)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)

rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
mae_rf = mean_absolute_error(y_test, y_pred_rf)
r2_rf = r2_score(y_test, y_pred_rf)

print(f"  - RMSE: {rmse_rf:.4f}")
print(f"  - MAE:  {mae_rf:.4f}")
print(f"  - R²:   {r2_rf:.4f}")

# Feature importance
feature_importance = pd.DataFrame({
    'feature': feature_cols,
    'importance': rf_model.feature_importances_
}).sort_values('importance', ascending=False)

print("\n  Top 10 Important Features:")
for idx, row in feature_importance.head(10).iterrows():
    print(f"    {row['feature']}: {row['importance']:.4f}")

# ============================================================================
# Model 5: Gradient Boosting
# ============================================================================
print("\n[6/6] Training Gradient Boosting model...")
gb_model = GradientBoostingRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, 
                                     random_state=42, n_jobs=-1)
gb_model.fit(X_train, y_train)
y_pred_gb = gb_model.predict(X_test)

rmse_gb = np.sqrt(mean_squared_error(y_test, y_pred_gb))
mae_gb = mean_absolute_error(y_test, y_pred_gb)
r2_gb = r2_score(y_test, y_pred_gb)

print(f"  - RMSE: {rmse_gb:.4f}")
print(f"  - MAE:  {mae_gb:.4f}")
print(f"  - R²:   {r2_gb:.4f}")

# ============================================================================
# Summary Results
# ============================================================================
print("\n" + "="*70)
print("MODEL COMPARISON SUMMARY")
print("="*70)

results = pd.DataFrame({
    'Model': ['Persistence', 'Linear Regression', 'Ridge Regression', 'Random Forest', 'Gradient Boosting'],
    'RMSE': [rmse_persistence, rmse_lr, rmse_ridge, rmse_rf, rmse_gb],
    'MAE': [mae_persistence, mae_lr, mae_ridge, mae_rf, mae_gb],
    'R2': [r2_persistence, r2_lr, r2_ridge, r2_rf, r2_gb]
})

print(results.to_string(index=False))

# Save results
results.to_csv(f'{OUTPUT_DIR}/baseline_model_results.csv', index=False)
print(f"\n✓ Results saved to: {OUTPUT_DIR}/baseline_model_results.csv")

# Save feature importance
feature_importance.to_csv(f'{OUTPUT_DIR}/feature_importance_random_forest.csv', index=False)
print(f"✓ Feature importance saved to: {OUTPUT_DIR}/feature_importance_random_forest.csv")

# ============================================================================
# Additional Analysis: Day-Ahead vs Real-Time Price Correlation
# ============================================================================
print("\n" + "="*70)
print("ADDITIONAL ANALYSIS")
print("="*70)

# Correlation between day-ahead and real-time prices
corr_da_rt = df['day_ahead_node_price_cny_per_mwh'].corr(df['real_time_node_price_cny_per_mwh'])
print(f"\nDay-Ahead vs Real-Time Price Correlation: {corr_da_rt:.4f}")

# Price volatility analysis
volatility_da = df['day_ahead_node_price_cny_per_mwh'].rolling(window=96).std()
volatility_rt = df['real_time_node_price_cny_per_mwh'].rolling(window=96).std()

print(f"Average Day-Ahead Volatility (24h window): {volatility_da.mean():.4f}")
print(f"Average Real-Time Volatility (24h window): {volatility_rt.mean():.4f}")

# Renewable energy impact
df_analysis = df.copy()
df_analysis['renewable_output'] = df_analysis['actual_local_wind_mw'] + df_analysis['actual_local_solar_mw']
df_analysis['total_generation'] = df_analysis['actual_total_generation_mw']
df_analysis['renewable_penetration'] = (df_analysis['renewable_output'] / df_analysis['total_generation']) * 100

corr_renewable_price = df_analysis['renewable_penetration'].corr(df_analysis['real_time_node_price_cny_per_mwh'])
print(f"\nRenewable Penetration vs Price Correlation: {corr_renewable_price:.4f}")

print("\n" + "="*70)
print("All experiments completed successfully!")
print("="*70)