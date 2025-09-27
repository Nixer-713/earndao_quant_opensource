import numpy as np
import pandas as pd
from util.norm import normalize_factor


def calc_vol_mean_reversion_factor(
    prices: pd.Series,
    lookback_period: int = 20,
    vol_window: int = 5,
) -> pd.Series:
    """Volatility mean-reversion indicator (波动率均值回归因子)."""
    returns = prices.pct_change()

    # Historical volatility and its moving average (历史波动率及其均值)
    historical_vol = returns.rolling(window=lookback_period).std()
    historical_vol_mean = historical_vol.rolling(window=lookback_period).mean()

    # Current short-term volatility (当前短窗波动率)
    current_vol = returns.rolling(window=vol_window).std()

    # Compare current vs historical volatility (对比当前与历史波动水平)
    vol_diff = (current_vol - historical_vol_mean) / historical_vol_mean
    factor = -vol_diff
    factor.name = "vol_mean_reversion_factor"

    return normalize_factor(factor)
