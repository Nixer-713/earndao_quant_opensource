import numpy as np
import pandas as pd
import talib as ta
from util.norm import normalize_factor


def adaptive_momentum_factor(
    data: pd.DataFrame,
    momentum_window: int = 20,
    vol_window: int = 100,
    std_window: int = 2000,
) -> pd.Series:
    """Adaptive momentum factor combining price, volatility, and volume (结合价格、波动率与成交量的自适应动量因子)."""
    returns = data["close"].pct_change()

    # Momentum signal over a short window (短窗平均动量信号)
    momentum = returns.rolling(window=momentum_window).mean()

    # Volatility adjustment using longer window (长窗波动率调节动量强度)
    volatility = returns.rolling(window=vol_window).std()
    vol_adjusted_momentum = momentum / volatility

    # Volume ratio to capture participation (成交量比率衡量参与度)
    volume_ma = data["volume"].rolling(window=momentum_window).mean()
    volume_ratio = data["volume"] / volume_ma

    # RSI-based directional tilt (利用 RSI 调整方向偏好)
    rsi = ta.RSI(data["close"].values, timeperiod=14)
    rsi_factor = (rsi - 50) / 50  # Normalise into [-1, 1] (归一化至 [-1, 1])

    # Combine all components into final score (综合各部分形成最终因子)
    factor = vol_adjusted_momentum * np.sign(volume_ratio - 1) * (1 + rsi_factor)
    factor.name = "adaptive_momentum"

    return normalize_factor(factor)
