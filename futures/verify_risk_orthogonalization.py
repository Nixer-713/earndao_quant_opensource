"""Orthogonalisation utilities for multi-factor research (多因子研究中的去相关工具)."""

from __future__ import annotations

import numpy as np
import pandas as pd

from model.random_forest import combine_factors_nonlinear
from util.norm import normalize_factor


def risk_orthogonalization(factors: pd.DataFrame) -> pd.DataFrame:
    """Apply eigen decomposition to decorrelate factors (通过特征分解实现去相关)."""
    corr_matrix = factors.corr()
    eigenvalues, eigenvectors = np.linalg.eigh(corr_matrix)
    orthogonal_factors = pd.DataFrame(
        np.dot(factors, eigenvectors),
        index=factors.index,
        columns=[f"orthogonal_factor_{i}" for i in range(len(factors.columns))],
    )
    return orthogonal_factors


def _standardize_and_clip(series: pd.Series) -> pd.Series:
    """Standardise series and clip extreme values (对序列做标准化并截断极值)."""
    if len(series) < 2000:
        return _percentile_scale(series)
    normalized = (series - series.rolling(window=2000).mean()) / series.rolling(window=2000).std()
    return normalized.clip(-3, 3)


def _percentile_scale(series: pd.Series) -> pd.Series:
    """Map values to a percentile-based range (将数值映射到基于百分位的区间)."""
    upper = series.quantile(0.9973)
    lower = series.quantile(0.0027)
    scaled = 6 * (series - lower) / (upper - lower) - 3
    return scaled.clip(-3, 3)


def process_orthogonalized_factors(orthogonal_factors: pd.DataFrame) -> pd.DataFrame:
    """Standardise orthogonal factors for downstream use (对去相关后的因子做标准化处理)."""
    processed = pd.DataFrame()
    for col in orthogonal_factors.columns:
        processed[col] = _standardize_and_clip(orthogonal_factors[col])
    return processed


def process_multi_factors_linear(factors: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Combine factors with equal weights after orthogonalisation (去相关后使用等权组合因子)."""
    orthogonal_factors = risk_orthogonalization(factors)
    processed_factors = process_orthogonalized_factors(orthogonal_factors)
    weights = np.ones(len(processed_factors.columns)) / len(processed_factors.columns)
    final_factor = (processed_factors * weights).sum(axis=1)
    final_factor.name = "linear_combined_factor"
    final_factor = normalize_factor(final_factor)
    return processed_factors, final_factor


def process_multi_factors_nonlinear(
    factors_df: pd.DataFrame,
    returns: pd.Series,
    model_type: str = "rf",
) -> tuple[pd.DataFrame, pd.Series]:
    """Combine factors via nonlinear model fitting (通过非线性模型组合因子)."""
    orthogonal_factors = risk_orthogonalization(factors_df)
    processed_factors = process_orthogonalized_factors(orthogonal_factors)
    final_factor, _model = combine_factors_nonlinear(
        factors_df=processed_factors, returns=returns, model_type=model_type
    )
    final_factor = normalize_factor(final_factor)
    final_factor.name = "nonlinear_combined_factor"
    return processed_factors, final_factor
