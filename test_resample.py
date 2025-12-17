from backend.resample import get_resampled_data

df_1s = get_resampled_data("BTCUSDT", "1S")
df_1m = get_resampled_data("BTCUSDT", "1T")
df_5m = get_resampled_data("BTCUSDT", "5T")

print("1 SECOND DATA")
print(df_1s.head())

print("\n1 MINUTE DATA")
print(df_1m.head())

print("\n5 MINUTE DATA")
print(df_5m.head())
