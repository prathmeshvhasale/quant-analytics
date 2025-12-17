from backend.resample import get_resampled_data
from backend.analytics import (
    compute_hedge_ratio,
    compute_spread,
    compute_zscore
)
from backend.alerts import check_zscore_alert

# Load resampled data
df1 = get_resampled_data("BTCUSDT", "1min")
df2 = get_resampled_data("ETHUSDT", "1min")

price1 = df1["close"]
price2 = df2["close"]

# Compute analytics
beta = compute_hedge_ratio(price1, price2)
spread = compute_spread(price1, price2, beta)
zscore = compute_zscore(spread)

# Set LOW threshold to force alert for testing
alert = check_zscore_alert(zscore, threshold=0.5)

print("Alert result:")
print(alert)
