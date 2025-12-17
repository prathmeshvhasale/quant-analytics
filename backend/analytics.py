import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller


# -----------------------------
# 1. OLS Hedge Ratio
# -----------------------------
def compute_hedge_ratio(price1: pd.Series, price2: pd.Series) -> float:
    """
    Compute hedge ratio using OLS regression
    price1 = alpha + beta * price2
    """
    price1, price2 = price1.align(price2, join="inner")

    X = sm.add_constant(price2)
    model = sm.OLS(price1, X).fit()

    beta = model.params.iloc[1]
    return beta



# -----------------------------
# 2. Spread
# -----------------------------
def compute_spread(price1: pd.Series, price2: pd.Series, beta: float) -> pd.Series:
    """
    Spread = price1 - beta * price2
    """
    price1, price2 = price1.align(price2, join="inner")
    spread = price1 - beta * price2
    return spread


# -----------------------------
# 3. Z-Score
# -----------------------------
def compute_zscore(spread: pd.Series) -> pd.Series:
    """
    Z-score of the spread
    """
    mean = spread.mean()
    std = spread.std()

    if std == 0:
        return pd.Series(index=spread.index, data=np.zeros(len(spread)))

    zscore = (spread - mean) / std
    return zscore


# -----------------------------
# 4. Rolling Correlation
# -----------------------------
def compute_rolling_correlation(
    price1: pd.Series,
    price2: pd.Series,
    window: int = 30
) -> pd.Series:
    """
    Rolling correlation between two price series
    """
    price1, price2 = price1.align(price2, join="inner")
    return price1.rolling(window).corr(price2)


# -----------------------------
# 5. ADF Test
# -----------------------------
def compute_adf_test(spread: pd.Series) -> dict:
    """
    Augmented Dickey-Fuller test for stationarity
    """
    spread = spread.dropna()

    if len(spread) < 20:
        return {
            "adf_statistic": None,
            "p_value": None
        }

    result = adfuller(spread)

    return {
        "adf_statistic": result[0],
        "p_value": result[1]
    }
