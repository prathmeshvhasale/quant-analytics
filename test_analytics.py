from backend.resample import get_resampled_data
from backend.analytics import (
    compute_hedge_ratio,
    compute_spread,
    compute_zscore,
    compute_rolling_correlation,
    compute_adf_test
)

# Load resampled data
df1 = get_resampled_data("BTCUSDT", "1min")
df2 = get_resampled_data("ETHUSDT", "1min")

# Use close prices
price1 = df1["close"]
price2 = df2["close"]

# 1. Hedge Ratio
beta = compute_hedge_ratio(price1, price2)
print("Hedge Ratio (beta):", beta)

# 2. Spread
spread = compute_spread(price1, price2, beta)
print("Spread sample:")
print(spread.head())

# 3. Z-Score
zscore = compute_zscore(spread)
print("Z-score sample:")
print(zscore.head())

# 4. Rolling Correlation
rolling_corr = compute_rolling_correlation(price1, price2, window=30)
print("Rolling Correlation sample:")
print(rolling_corr.dropna().head())

# 5. ADF Test
adf_result = compute_adf_test(spread)
print("ADF Test Result:")
print(adf_result)
