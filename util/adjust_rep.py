import numpy as np
import pandas as pd


def adjust_positions(factors: pd.DataFrame, threshold: float) -> pd.Series:
    """Adjust positions only when factor moves beyond a threshold (仅当因子变化超过阈值时才调整仓位)."""
    # Compute factor change between rows (逐行计算因子变化量)
    factor_change = factors.diff().fillna(0)

    # Keep positions where change exceeds threshold (当变化幅度超过阈值时保留仓位)
    positions = np.where(np.abs(factor_change) >= threshold, factors, 0)

    return pd.Series(positions, index=factors.index)

# Example usage placeholder (示例用法占位)
# factors = pd.DataFrame(...)  # Provide factor series (填写因子序列)
# positions = adjust_positions(factors, threshold=0.01)
