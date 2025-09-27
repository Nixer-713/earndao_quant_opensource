import pandas as pd
import numpy as np


def calculate_max_drawdown(net_values: pd.Series):
    """Compute maximum drawdown and period (计算最大回撤及其区间)."""
    # Track cumulative peak values (记录截至当前的历史最高值)
    peak = net_values.cummax()

    # Measure drawdown from the peak (计算相对峰值的回撤幅度)
    drawdown = (net_values - peak) / peak

    # Identify the minimum drawdown point (找到回撤最深的位置)
    end_index = drawdown.idxmin()

    # Locate the start point where the peak occurred (回撤起点对应历史最高值位置)
    start_index = net_values.loc[:end_index].idxmax()

    # Return the maximum drawdown value (提取最大回撤的数值)
    max_drawdown = drawdown.loc[end_index]

    return max_drawdown, start_index, end_index


def calculate_max_single_loss(net_values: pd.Series, leverage: float):
    """Evaluate the largest single-period loss relative to leverage (评估相对于杠杆的最大单次亏损)."""
    returns = net_values.diff()
    loss_index = returns.idxmin()
    max_single_loss = abs(returns.loc[loss_index])

    # Current net value at the loss timestamp (亏损发生时的净值水平)
    current_net_value = net_values.loc[loss_index] if loss_index in net_values.index else np.nan

    # Derive liquidation threshold under the given leverage (根据杠杆推导平仓阈值)
    liquidation_threshold = current_net_value / leverage
    is_liquidated = max_single_loss > liquidation_threshold
    status = "liquidated (已爆仓)" if is_liquidated else "safe (未爆仓)"

    return max_single_loss, loss_index, is_liquidated, status
