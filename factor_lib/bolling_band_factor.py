import pandas as pd
import talib as ta
from util.norm import normalize_factor


def bolling_band_factor_generator(price_df: pd.DataFrame) -> pd.Series:
    """Construct a Bollinger band position factor (构建布林带位置因子)."""
    # Compute Bollinger bands on closing prices (基于收盘价计算布林带)
    upper, middle, lower = ta.BBANDS(
        price_df["close"], timeperiod=100, nbdevup=2, nbdevdn=2, matype=0
    )

    # Measure where price sits within the band (衡量价格位于布林带中的位置)
    factor_raw = (price_df["close"] - lower) / (upper - lower)
    price_df = price_df.copy()
    price_df["bolling_band_factor"] = factor_raw

    return normalize_factor(price_df["bolling_band_factor"])
