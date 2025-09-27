"""Simple ensemble models for combining factors (用于因子组合的简易集成模型)."""
from __future__ import annotations

from typing import Tuple

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import TimeSeriesSplit

try:
    from xgboost import XGBRegressor  # type: ignore
except ImportError:  # pragma: no cover - optional dependency (可选依赖)
    XGBRegressor = None  # type: ignore


def _select_estimator(model_type: str):
    """Return an estimator based on model_type (根据模型类型返回相应估计器)."""
    if model_type == "xgb":
        if XGBRegressor is None:
            raise ImportError("xgboost is required for model_type='xgb' (使用 xgb 需安装 xgboost)")
        return XGBRegressor(
            n_estimators=100,
            max_depth=5,
            learning_rate=0.05,
            min_child_weight=30,
            subsample=0.7,
            colsample_bytree=0.7,
            random_state=42,
        )

    # Default to random forest regressor (默认使用随机森林回归)
    return RandomForestRegressor(
        n_estimators=200,
        max_depth=6,
        min_samples_leaf=50,
        random_state=42,
    )


def combine_factors_nonlinear(
    factors_df: pd.DataFrame,
    returns: pd.Series,
    model_type: str = "rf",
    n_splits: int = 5,
) -> Tuple[pd.Series, object]:
    """Blend factors via nonlinear model and return fitted estimator (使用非线性模型组合因子并返回估计器)."""
    if factors_df.empty or returns.empty:
        raise ValueError("factors_df and returns must not be empty (输入数据不能为空)")

    X = factors_df.copy()
    y = returns.copy()

    # Align indexes and drop missing observations (对齐索引并清理缺失值)
    X, y = X.align(y, join="inner", axis=0)
    valid_mask = ~(X.isna().any(axis=1) | y.isna())
    X = X[valid_mask].fillna(method="ffill")
    y = y[valid_mask].fillna(method="ffill")

    predictions = pd.Series(index=X.index, dtype=float)
    estimator = _select_estimator(model_type)
    splitter = TimeSeriesSplit(n_splits=n_splits)

    for train_idx, test_idx in splitter.split(X):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train = y.iloc[train_idx]
        estimator.fit(X_train, y_train)
        predictions.iloc[test_idx] = estimator.predict(X_test)

    predictions = predictions.reindex(returns.index)
    predictions = predictions.fillna(method="ffill").fillna(method="bfill")
    predictions.name = "combined_factor"

    if predictions.isna().all():
        raise RuntimeError("Predictions are all NaN; check factor inputs (预测全为 NaN，请检查输入因子)")

    score = r2_score(returns.loc[predictions.index], predictions)
    print(f"R-squared score: {score:.4f}")

    return predictions, estimator
