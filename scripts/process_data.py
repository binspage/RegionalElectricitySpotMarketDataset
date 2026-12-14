"""
Regional Electricity Spot Market Dataset - Data Processing Script
Processes raw data for public release with desensitization and standardization.
"""

import pandas as pd
import numpy as np
import os

# ============================================================================
# Configuration
# ============================================================================
INPUT_FILE = r"D:\path\to\your\raw_data.csv"
OUTPUT_DIR = r"D:\path\to\output\electricity-dataset"
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "data", "spot_market_data.csv")
OUTPUT_PARQUET = os.path.join(OUTPUT_DIR, "data", "spot_market_data.parquet")

# Random seed for reproducibility
np.random.seed(42)

# ============================================================================
# Column Name Mapping (Original Language -> English)
# ============================================================================
COLUMN_MAP = {
    # Time columns
    '日期': 'date',
    '时刻': 'time',
    
    # Generation forecast
    '发电总出力预测信息_发电总出力(MW)': 'forecast_total_generation_mw',
    '地方电预测信息_风电(MW)': 'forecast_local_wind_mw',
    '地方电预测信息_光伏(MW)': 'forecast_local_solar_mw',
    '地方电预测信息_火电(MW)': 'forecast_local_thermal_mw',
    '地方电预测信息_水电(MW)': 'forecast_local_hydro_mw',
    
    # Reserve forecast
    '备用预测信息_正备用(MW)': 'forecast_positive_reserve_mw',
    '备用预测信息_负备用(MW)': 'forecast_negative_reserve_mw',
    '备用预测信息_一次调频备用(MW)': 'forecast_primary_frequency_reserve_mw',
    
    # Pumped storage
    '抽蓄电站出力计划_预测出力(MW)': 'forecast_pumped_storage_output_mw',
    
    # Hydro (including pumped storage)
    '水电（含抽蓄）总出力预测信息_水电（含抽蓄）总出力(MW)': 'forecast_hydro_with_pumped_storage_total_mw',
    
    # Spot new energy forecast (D, D+1, D+2)
    '现货新能源总出力_D日(MW)': 'spot_new_energy_forecast_day0_mw',
    '现货新能源总出力_D+1日(MW)': 'spot_new_energy_forecast_day1_mw',
    '现货新能源总出力_D+2日(MW)': 'spot_new_energy_forecast_day2_mw',
    
    # System-wide new energy forecast
    '统调新能源出力信息_光伏出力预测(MW)': 'forecast_system_solar_output_mw',
    '统调新能源出力信息_风电出力预测(MW)': 'forecast_system_wind_output_mw',
    
    # Load forecast
    '负荷预测信息_统调负荷(MW)': 'forecast_dispatchable_load_mw',
    '负荷预测信息_省内A类电源(MW)': 'forecast_province_category_a_power_mw',
    '负荷预测信息_省内B类电源(MW)': 'forecast_province_category_b_power_mw',
    '负荷预测信息_地方电源出力(MW)': 'forecast_local_power_output_mw',
    '负荷预测信息_西电东送电力(MW)': 'forecast_west_to_east_power_mw',
    '负荷预测信息_粤港联络线(MW)': 'forecast_cross_border_interconnection_mw',
    
    # Local generation actual
    '地方电实际信息_风电(MW)': 'actual_local_wind_mw',
    '地方电实际信息_光伏(MW)': 'actual_local_solar_mw',
    '地方电实际信息_火电(MW)': 'actual_local_thermal_mw',
    '地方电实际信息_水电(MW)': 'actual_local_hydro_mw',
    '地方电实际信息_生物质(MW)': 'actual_local_biomass_mw',
    '地方电实际信息_其他(MW)': 'actual_local_other_mw',
    
    # Reserve actual
    '备用实际信息_正备用(MW)': 'actual_positive_reserve_mw',
    '备用实际信息_负备用(MW)': 'actual_negative_reserve_mw',
    '备用实际信息_一次调频备用(MW)': 'actual_primary_frequency_reserve_mw',
    
    # Unit output
    '机组出力情况_发电总出力(MW)': 'actual_total_generation_mw',
    '机组出力情况_统调系统实际负荷(MW)': 'actual_system_dispatchable_load_mw',
    '机组出力情况_新能源总出力(MW)': 'actual_new_energy_output_mw',
    '机组出力情况_水电（含抽蓄）总出力(MW)': 'actual_hydro_with_pumped_storage_mw',
    
    # West-to-East power transmission channels
    '西电东送各通道实际信息_楚穗直流(MW)': 'actual_wte_chusui_dc_mw',
    '西电东送各通道实际信息_高肇直流(MW)': 'actual_wte_gaozhao_dc_mw',
    '西电东送各通道实际信息_海南送广东总加(MW)': 'actual_wte_hainan_to_gd_total_mw',
    '西电东送各通道实际信息_昆柳龙直流(MW)': 'actual_wte_kunliulong_dc_mw',
    '西电东送各通道实际信息_牛从直流(MW)': 'actual_wte_niucong_dc_mw',
    '西电东送各通道实际信息_普侨直流(MW)': 'actual_wte_puqiao_dc_mw',
    '西电东送各通道实际信息_三峡(MW)': 'actual_wte_three_gorges_mw',
    '西电东送各通道实际信息_天广直流(MW)': 'actual_wte_tianguang_dc_mw',
    '西电东送各通道实际信息_新东直流(MW)': 'actual_wte_xindong_dc_mw',
    '西电东送各通道实际信息_兴安直流(MW)': 'actual_wte_xingan_dc_mw',
    '西电东送各通道实际信息_玉茂桂山贺罗梧罗总加(MW)': 'actual_wte_ymaoguoshan_heluowu_total_mw',
    
    # Load actual
    '负荷实际信息_统调负荷(MW)': 'actual_dispatchable_load_mw',
    '负荷实际信息_省内A类电源(MW)': 'actual_province_category_a_power_mw',
    '负荷实际信息_省内B类电源(MW)': 'actual_province_category_b_power_mw',
    '负荷实际信息_地方电源出力(MW)': 'actual_local_power_output_mw',
    '负荷实际信息_西电东送电力(MW)': 'actual_wte_power_mw',
    '负荷实际信息_粤港联络线(MW)': 'actual_cross_border_interconnection_mw',
    
    # Prices
    '日前节点电价(元/MWh)': 'day_ahead_node_price_cny_per_mwh',
    '实时节点电价(元/MWh)': 'real_time_node_price_cny_per_mwh',
    '日前结算电价': 'day_ahead_settlement_price_cny_per_mwh',
    '实时结算电价': 'real_time_settlement_price_cny_per_mwh',
}

# ============================================================================
# Desensitization Functions
# ============================================================================

def desensitize_price(series, scale_factor=0.01, offset=50.0):
    """
    Desensitize price data by applying affine transformation.
    P_desensitized = P_original * scale_factor + offset
    
    This preserves the relative variation and correlation structure
    while masking absolute price levels.
    """
    return series * scale_factor + offset


def desensitize_power(series, scale_factor=0.1, offset=100.0):
    """
    Desensitize power/output data by applying affine transformation.
    P_desensitized = P_original * scale_factor + offset
    
    Preserves temporal patterns and correlations while masking absolute values.
    """
    return series * scale_factor + offset


def desensitize_channel_power(series):
    """
    Desensitize West-to-East transmission channel data.
    Uses a different transformation to add diversity.
    """
    # Add small noise and apply affine transformation
    noise = np.random.normal(0, 5, len(series))
    return (series + noise) * 0.15 + 200


# ============================================================================
# Main Processing
# ============================================================================

def main():
    print("=" * 70)
    print("Regional Electricity Spot Market Dataset - Processing Script")
    print("=" * 70)
    
    # Create output directories
    os.makedirs(os.path.join(OUTPUT_DIR, "data"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, "docs"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, "scripts"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, "examples"), exist_ok=True)
    
    # Read raw data
    print(f"\n[1/6] Reading raw data from {INPUT_FILE}...")
    df = pd.read_csv(INPUT_FILE)
    print(f"  - Raw shape: {df.shape}")
    print(f"  - Columns: {len(df.columns)}")
    print(f"  - Date range: {df['日期'].min()} to {df['日期'].max()}")
    
    # Rename columns
    print("\n[2/6] Renaming columns to English...")
    df = df.rename(columns=COLUMN_MAP)
    print(f"  - Renamed {len(COLUMN_MAP)} columns")
    
    # Parse datetime
    print("\n[3/6] Processing datetime...")
    df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])
    df = df.drop(columns=['date', 'time'])
    df = df[['datetime'] + [c for c in df.columns if c != 'datetime']]
    print(f"  - Created unified datetime column")
    
    # Identify column categories for desensitization
    price_cols = [c for c in df.columns if 'price' in c]
    channel_cols = [c for c in df.columns if 'wte_' in c]
    power_cols = [c for c in df.columns if c.endswith('_mw') and c not in channel_cols]
    
    print(f"\n[4/6] Desensitizing data...")
    print(f"  - Price columns: {len(price_cols)}")
    print(f"  - Power columns: {len(power_cols)}")
    print(f"  - Channel columns: {len(channel_cols)}")
    
    # Apply desensitization
    for col in price_cols:
        df[col] = desensitize_price(df[col])
        print(f"    [OK] Desensitized price: {col}")
    
    for col in power_cols:
        df[col] = desensitize_power(df[col])
        print(f"    [OK] Desensitized power: {col}")
    
    for col in channel_cols:
        df[col] = desensitize_channel_power(df[col])
        print(f"    [OK] Desensitized channel: {col}")
    
    # Handle missing values
    print("\n[5/6] Handling missing values...")
    missing_before = df.isnull().sum().sum()
    print(f"  - Missing values before: {missing_before}")
    
    # For time series, use forward fill then backward fill for remaining
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].ffill().bfill()
    
    missing_after = df.isnull().sum().sum()
    print(f"  - Missing values after: {missing_after}")
    
    # Add metadata columns
    print("\n[6/6] Adding metadata and saving...")
    df['hour'] = df['datetime'].dt.hour
    df['minute'] = df['datetime'].dt.minute
    df['day_of_week'] = df['datetime'].dt.dayofweek  # 0=Monday
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    df['quarter'] = df['datetime'].dt.quarter
    df['month'] = df['datetime'].dt.month
    
    # Reorder columns: datetime first, then metadata, then data
    meta_cols = ['datetime', 'hour', 'minute', 'day_of_week', 'is_weekend', 'month', 'quarter']
    data_cols = [c for c in df.columns if c not in meta_cols]
    df = df[meta_cols + data_cols]
    
    # Round to reasonable precision
    for col in df.columns:
        if df[col].dtype in [np.float64, np.float32]:
            df[col] = df[col].round(4)
    
    # Save CSV
    print(f"\n  - Saving CSV to {OUTPUT_CSV}...")
    df.to_csv(OUTPUT_CSV, index=False, float_format='%.4f')
    
    # Save Parquet (if pyarrow available)
    try:
        print(f"  - Saving Parquet to {OUTPUT_PARQUET}...")
        df.to_parquet(OUTPUT_PARQUET, index=False)
        print("    [OK] Parquet saved successfully")
    except ImportError:
        print("    - Parquet skipped (pyarrow not installed)")
    
    # Print summary
    print("\n" + "=" * 70)
    print("Processing Complete!")
    print("=" * 70)
    print(f"  - Output shape: {df.shape}")
    print(f"  - Date range: {df['datetime'].min()} to {df['datetime'].max()}")
    print(f"  - Time resolution: 15 minutes")
    print(f"  - Total records: {len(df):,}")
    print(f"\n  - Columns ({len(df.columns)}):")
    for i, col in enumerate(df.columns, 1):
        print(f"      {i:2d}. {col}")
    
    # Generate data statistics
    print("\n" + "=" * 70)
    print("Data Statistics (Desensitized)")
    print("=" * 70)
    price_stats = df[price_cols].describe()
    print("\nPrice Columns Statistics:")
    print(price_stats.to_string())
    
    print(f"\nFiles saved to: {OUTPUT_DIR}")
    print("=" * 70)


if __name__ == "__main__":
    main()