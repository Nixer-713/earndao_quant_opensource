"""Net value calculation helpers for factor portfolios (因子组合净值计算工具)."""

import numpy as np
import pandas as pd


FEE_RATE = 0.0002  # Transaction cost per unit turnover (每单位换仓的假设交易成本)


def cal_net_values(pos: pd.Series, ret: pd.Series) -> pd.Series:
    """Compute net value with transaction costs (计算包含交易成本的净值序列)."""
    position_changes = np.hstack((pos.iloc[0], np.diff(pos)))
    net_values = 1 + (pos * ret - np.abs(position_changes) * FEE_RATE).cumsum()
    net_values = net_values.dropna().clip(lower=0)
    return net_values


def cal_net_values_before_rebate(pos: pd.Series, ret: pd.Series) -> pd.Series:
    """Compute net value without transaction costs (计算不含交易成本的净值序列)."""
    net_values = 1 + (pos * ret).cumsum()
    return net_values.dropna().clip(lower=0)
