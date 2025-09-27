"""Demonstration of multi-factor research workflow (多因子研究流程演示脚本)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import talib as ta

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from calculate_net_vaules import cal_net_values, cal_net_values_before_rebate
from util.sharpe_calculatio import cal_sharp
from verify_risk_orthogonalization import (
    process_multi_factors_linear,
    process_multi_factors_nonlinear,
)
from factor_lib.alpha101 import get_alpha
from factor_lib.bolling_band_factor import bolling_band_factor_generator
from factor_lib.liquidity_factor import (
    buy_pressure,
    price_efficiency,
    price_strength,
    price_volume_divergence,
    trade_activity,
    volume_imbalance,
    volume_weighted_momentum,
    volatility_adjusted_momentum,
)
from factor_lib.momentum_vol_factor import adaptive_momentum_factor
from factor_lib.volatility_factor import calc_vol_mean_reversion_factor

SAMPLE_DATA = PROJECT_ROOT / "data" / "examples" / "sample_ohlcv.csv"


def load_sample_ohlcv(path: Path = SAMPLE_DATA) -> pd.DataFrame:
    """Load sample OHLCV data and return a time-indexed frame (加载示例 OHLCV 数据并返回时间索引的 DataFrame)."""
    df = pd.read_csv(path, parse_dates=["trade_date"])
    df = df.set_index("trade_date").sort_index()
    return df


def build_factor_frame(ohlcv: pd.DataFrame) -> pd.DataFrame:
    """Build a factor table from synthetic OHLCV data (基于示例数据构建因子表)."""
    bolling_band = bolling_band_factor_generator(ohlcv)
    vol_factor = calc_vol_mean_reversion_factor(ohlcv["close"])
    momentum_factor = adaptive_momentum_factor(ohlcv)
    normalized_volatility_adjusted_momentum = volatility_adjusted_momentum(ohlcv)
    normalized_volume_weighted_momentum = volume_weighted_momentum(ohlcv)
    normalized_buy_pressure = buy_pressure(ohlcv)
    normalized_price_efficiency = price_efficiency(ohlcv)
    normalized_price_volume_divergence = price_volume_divergence(ohlcv)
    normalized_trade_activity = trade_activity(ohlcv)
    normalized_price_strength = price_strength(ohlcv)
    normalized_volume_imbalance = volume_imbalance(ohlcv)
    alphas = get_alpha(ohlcv)

    factors = pd.DataFrame({
        "bolling_band": bolling_band,
        "volatility": vol_factor,
        "adaptive_momentum": momentum_factor,
        "volatility_adjusted_momentum": normalized_volatility_adjusted_momentum,
        "volume_weighted_momentum": normalized_volume_weighted_momentum,
        "buy_pressure": normalized_buy_pressure,
        "price_efficiency": normalized_price_efficiency,
        "price_volume_divergence": normalized_price_volume_divergence,
        "trade_activity": normalized_trade_activity,
        "price_strength": normalized_price_strength,
        "volume_imbalance": normalized_volume_imbalance,
        "alpha005": alphas.get("alpha005"),
    })

    return factors.dropna(how="all")


def evaluate_factors(factors: pd.DataFrame, returns: pd.Series) -> None:
    """Compare linear vs nonlinear factor blends (对比线性与非线性组合效果)."""
    processed_linear, final_linear = process_multi_factors_linear(factors)
    processed_nonlinear, final_nonlinear = process_multi_factors_nonlinear(
        factors, returns, model_type="rf"
    )

    for label, final_factor in {
        "linear": final_linear,
        "nonlinear": final_nonlinear,
    }.items():
        net_values = cal_net_values(final_factor, returns)
        net_values_before_fee = cal_net_values_before_rebate(final_factor, returns)
        sharpe = cal_sharp(net_values.dropna())
        print(f"{label} factor sharpe: {sharpe:.4f}")

        plt.figure(figsize=(10, 4))
        plt.plot(net_values.index, net_values.values, label="with_fee")
        plt.plot(net_values_before_fee.index, net_values_before_fee.values, label="before_fee")
        plt.title(f"Net Value Curve ({label})")
        plt.xlabel("Date")
        plt.ylabel("Net Value")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
        plt.gcf().autofmt_xdate()
        plt.tight_layout()
        plt.show()

        plt.figure(figsize=(6, 4))
        plt.scatter(final_factor, returns.loc[final_factor.index], alpha=0.6)
        plt.xlabel("Combined Factor")
        plt.ylabel("Forward Return")
        plt.title(f"Factor vs Return ({label})")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()


def run_demo(data_path: Path = SAMPLE_DATA) -> None:
    """Run the end-to-end demonstration using sample data (使用示例数据运行端到端演示)."""
    ohlcv = load_sample_ohlcv(data_path)
    returns = ohlcv["close"].pct_change().shift(-1).fillna(0)
    factors = build_factor_frame(ohlcv)
    evaluate_factors(factors, returns)


if __name__ == "__main__":
    run_demo()
