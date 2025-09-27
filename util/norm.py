import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def normalize_factor(factor: pd.Series, window: int = 200) -> pd.Series:
    """Normalize factor values with winsorisation and scaling (通过截尾与缩放对因子值做标准化)."""
    if len(factor) < window:
        upper = factor.quantile(0.9973)
        lower = factor.quantile(0.0027)
        scaled = 6 * (factor - lower) / (upper - lower) - 3
        scaled = scaled.clip(-3, 3)
    else:
        mean_ewm = factor.ewm(span=window, adjust=False).mean()
        std_ewm = factor.ewm(span=window, adjust=False).std()
        scaled = ((factor - mean_ewm) / (std_ewm + 1e-9)).clip(-3, 3)

    # Remove micro signals below threshold (将绝对值低于阈值的信号置零)
    threshold = 0.1
    filtered = scaled.fillna(0).where(lambda x: np.abs(x) >= threshold, 0)
    return filtered.round(4)


def normalize_factor_quantile_discrete_vectorized(
    factor: pd.Series,
    window: int = 100,
    target_range: tuple[float, float] = (-3, 3),
    step: float = 0.5,
) -> pd.Series:
    """Map rolling percentiles to a discrete range (将滚动百分位映射到离散区间)."""
    n_bins = int((target_range[1] - target_range[0]) / step) + 1
    bin_edges = np.linspace(0, 1, n_bins)
    bin_values = np.linspace(target_range[0], target_range[1], n_bins)

    def rolling_percentile(series: pd.Series) -> float:
        """Return percentile of the latest value (返回窗口最后一项的百分位)."""
        return series.rank(pct=True).iloc[-1]

    percentiles = factor.rolling(window=window, min_periods=window).apply(
        rolling_percentile, raw=False
    )

    # Assign percentiles to discrete bins (将百分位落入对应的离散区间)
    bin_indices = np.searchsorted(bin_edges, percentiles, side="right") - 1
    bin_indices = np.clip(bin_indices, 0, len(bin_values) - 1)

    return pd.Series(bin_values[bin_indices], index=factor.index)


def discretize_factor(factor: pd.Series, step: float = 0.25) -> pd.Series:
    """Round factors to fixed steps within [-3, 3] (将因子值在 [-3, 3] 内按步长离散化)."""
    min_val, max_val = -3, 3

    def discretize_value(value: float) -> float:
        """Snap a value to the discrete grid (将数值映射到离散网格)."""
        grid_point = np.round((value - min_val) / step) * step + min_val
        return float(np.clip(grid_point, min_val, max_val))

    return factor.apply(discretize_value)


def decorrelate_factors_with_pca(
    df: pd.DataFrame,
    factors: list[str],
    n_components: float = 0.95,
) -> pd.DataFrame:
    """Apply PCA to remove factor collinearity (通过 PCA 降低因子共线性)."""
    if df.empty:
        return pd.DataFrame()

    # Drop NaNs before training (在建模前去除缺失值)
    clean_factors_df = df.dropna().copy()
    if clean_factors_df.empty:
        print("Warning: factor DataFrame is empty after dropping NaNs (警告：删除缺失值后数据为空)")
        return pd.DataFrame()

    # Build a pipeline with scaling and PCA (使用标准化+PCA 的管线)
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("pca", PCA(n_components=n_components)),
    ])

    principal_components = pipeline.fit_transform(clean_factors_df[factors])
    pca_model = pipeline.named_steps["pca"]

    print(
        "Original factor count: "
        f"{pca_model.n_features_in_} (原始因子维度)"
    )
    print(
        "Selected principal components: "
        f"{pca_model.n_components_} (保留的主成分数量)"
    )
    print(
        "Explained variance ratio: "
        f"{np.round(pca_model.explained_variance_ratio_, 3)} (各主成分方差贡献)"
    )
    print(
        "Cumulative variance: "
        f"{np.sum(pca_model.explained_variance_ratio_):.4f} (累计方差贡献)"
    )

    clean_factors_df[factors] = principal_components

    print(
        "Post-PCA correlation matrix:\n"
        f"{clean_factors_df[factors].corr().round(3)} (PCA 后因子相关系数矩阵)"
    )

    return clean_factors_df
