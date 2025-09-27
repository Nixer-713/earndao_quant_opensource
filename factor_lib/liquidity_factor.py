import pandas as pd
import numpy as np
from util.norm import normalize_factor


def volatility_adjusted_momentum(
    df: pd.DataFrame,
    price_col: str = "close",
    vol_window: int = 20,
) -> pd.Series:
    """Calculate volatility-adjusted momentum (计算波动率调整后的动量)."""
    returns = df[price_col].pct_change()
    volatility = returns.rolling(vol_window).std()
    return normalize_factor(returns / (volatility + 1e-6))


def volume_weighted_momentum(df: pd.DataFrame, volume_window: int = 10) -> pd.Series:
    """Momentum scaled by trading volume (以成交量加权的动量)."""
    returns = df["close"].pct_change()
    volume_ratio = df["volume"] / df["volume"].rolling(volume_window).mean()
    return normalize_factor(returns * volume_ratio)


def buy_pressure(df: pd.DataFrame, window: int = 10) -> pd.Series:
    """Taker buy ratio over time (统计买方主动成交占比)."""
    return normalize_factor(
        (df["taker buy base asset volume"] / df["volume"]).rolling(window).mean()
    )


def price_efficiency(df: pd.DataFrame) -> pd.Series:
    """Measure price movement efficiency (衡量价格变动效率)."""
    high_low_range = (df["high"] - df["low"]).abs()
    close_change = df["close"].diff().abs()
    return normalize_factor(close_change / (high_low_range + 1e-6))


def price_volume_divergence(df: pd.DataFrame, window: int = 20) -> pd.Series:
    """Price-volume divergence indicator (价格与成交量偏离指标)."""
    price_ma = df["close"].rolling(window).mean()
    volume_ma = df["volume"].rolling(window).mean()
    return normalize_factor((df["close"] / price_ma - df["volume"] / volume_ma))


def volatility_regime(
    df: pd.DataFrame,
    short_window: int = 5,
    long_window: int = 60,
    lookback: int = 20,
) -> pd.Series:
    """Track volatility regime shifts (跟踪波动率所处的区间状态)."""
    returns = df["close"].pct_change()
    current_vol = returns.rolling(short_window).std()
    historical_vol = returns.rolling(long_window).std()

    vol_min = historical_vol.rolling(lookback).min()
    vol_max = historical_vol.rolling(lookback).max()

    return normalize_factor((current_vol - vol_min) / (vol_max - vol_min + 1e-6))


def trade_activity(df: pd.DataFrame, window: int = 20) -> pd.Series:
    """Relative number of trades (成交笔数的相对活跃度)."""
    return normalize_factor(
        (df["number of trades"] / df["number of trades"].rolling(window).mean() - 1)
    )


def price_strength(df: pd.DataFrame) -> pd.Series:
    """Close proximity to high-low range (收盘价在波动区间中的位置)."""
    return normalize_factor((df["close"] - df["low"]) / (df["high"] - df["low"] + 1e-6))


def volume_imbalance(df: pd.DataFrame, window: int = 10) -> pd.Series:
    """Net taker volume imbalance (买卖双方成交量失衡)."""
    taker_buy_ratio = df["taker buy quote asset volume"] / df["quote asset volume"]
    return normalize_factor(taker_buy_ratio.rolling(window).mean() - 0.5)


def multi_period_momentum(
    df: pd.DataFrame,
    lookback_periods: list[int] | None = None,
) -> pd.Series:
    """Aggregate momentum across multiple horizons (聚合多周期动量信号)."""
    if lookback_periods is None:
        lookback_periods = [5, 10, 20]

    momentum_signals = []
    for period in lookback_periods:
        mom = df["close"] / df["close"].shift(period) - 1
        momentum_signals.append(mom)
    return normalize_factor(sum(momentum_signals) / len(momentum_signals))
