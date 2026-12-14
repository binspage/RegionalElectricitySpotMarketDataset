"""
Update column names in the dataset to remove geographic references
"""
import pandas as pd

# File paths
DATA_FILE = r"D:\Users\Bin\Documents\deepseek-harness\default-workspace\gd-electricity-dataset\data\spot_market_data.csv"

# Column mapping
COLUMN_MAPPING = {
    'forecast_province_category_a_power_mw': 'forecast_category_a_power_mw',
    'forecast_province_category_b_power_mw': 'forecast_category_b_power_mw',
    'forecast_west_to_east_power_mw': 'forecast_inter_regional_power_mw',
    'forecast_guangdong_hk_interconnection_mw': 'forecast_cross_border_interconnection_mw',
    'actual_wte_chusui_dc_mw': 'actual_inter_regional_dc_channel_1_mw',
    'actual_wte_gaozhao_dc_mw': 'actual_inter_regional_dc_channel_2_mw',
    'actual_wte_hainan_to_gd_total_mw': 'actual_inter_regional_total_1_mw',
    'actual_wte_kunliulong_dc_mw': 'actual_inter_regional_dc_channel_3_mw',
    'actual_wte_niucong_dc_mw': 'actual_inter_regional_dc_channel_4_mw',
    'actual_wte_puqiao_dc_mw': 'actual_inter_regional_dc_channel_5_mw',
    'actual_wte_three_gorges_mw': 'actual_inter_regional_hydro_mw',
    'actual_wte_tianguang_dc_mw': 'actual_inter_regional_dc_channel_6_mw',
    'actual_wte_xindong_dc_mw': 'actual_inter_regional_dc_channel_7_mw',
    'actual_wte_xingan_dc_mw': 'actual_inter_regional_dc_channel_8_mw',
    'actual_wte_ymaoguoshan_heluowu_total_mw': 'actual_inter_regional_total_2_mw',
    'actual_wte_power_mw': 'actual_inter_regional_power_mw',
    'actual_province_category_a_power_mw': 'actual_category_a_power_mw',
    'actual_province_category_b_power_mw': 'actual_category_b_power_mw',
    'actual_guangdong_hk_interconnection_mw': 'actual_cross_border_interconnection_mw',
}

print("Reading data file...")
df = pd.read_csv(DATA_FILE)

print(f"Original columns: {len(df.columns)}")
print("\nRenaming columns...")

# Rename columns
for old_col, new_col in COLUMN_MAPPING.items():
    if old_col in df.columns:
        df.rename(columns={old_col: new_col}, inplace=True)
        print(f"  [OK] {old_col} -> {new_col}")
    else:
        print(f"  [SKIP] {old_col} not found")

print(f"\nSaving updated data...")
df.to_csv(DATA_FILE, index=False, float_format='%.4f')

print("\n" + "="*60)
print("Column names updated successfully!")
print("="*60)
print(f"\nFinal columns ({len(df.columns)}):")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:2d}. {col}")