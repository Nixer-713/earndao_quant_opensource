"""Sample script for generating candidate factors with gplearn (使用 gplearn 生成候选因子的示例脚本)."""
from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from gplearn.fitness import make_fitness
from gplearn.genetic import SymbolicTransformer

warnings.filterwarnings("ignore")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_DATA = PROJECT_ROOT / "data" / "examples" / "sample_ohlcv.csv"


def load_training_data(path: Path = SAMPLE_DATA) -> tuple[np.ndarray, np.ndarray]:
    """Prepare training arrays for gplearn (为 gplearn 准备训练数据矩阵)."""
    df = pd.read_csv(path, parse_dates=["trade_date"])
    df = df.sort_values("trade_date").reset_index(drop=True)
    df["ret"] = df["close"].pct_change().shift(-1)
    df = df.dropna()

    X = df[["open", "high", "low", "close", "volume"]].to_numpy()
    y = df["ret"].to_numpy()
    return np.nan_to_num(X), np.nan_to_num(y)


def run_symbolic_transformer(
    X: np.ndarray,
    y: np.ndarray,
    population_size: int = 500,
    generations: int = 20,
) -> SymbolicTransformer:
    """Run gplearn symbolic transformer to mine factors (运行 gplearn 符号转换器挖掘因子)."""

    def sharpe_like(y_true, y_pred, _weights):
        """Sharpe-style custom fitness metric (仿夏普比率的自定义适应度)."""
        diff = y_pred - y_true
        mean = np.mean(diff)
        std = np.std(diff)
        return mean / (std + 1e-8)

    sharpe_fitness = make_fitness(func=sharpe_like, greater_is_better=True)

    transformer = SymbolicTransformer(
        population_size=population_size,
        generations=generations,
        hall_of_fame=20,
        metric=sharpe_fitness,
        init_depth=(2, 6),
        function_set=("add", "sub", "mul", "div", "log", "sqrt", "sin", "cos"),
        n_components=5,
        parsimony_coefficient=0.0025,
        random_state=42,
        n_jobs=1,
        verbose=1,
    )

    transformer.fit(X, y)
    return transformer


def main() -> None:
    """Entry point for the demo run (示例脚本入口函数)."""
    X, y = load_training_data()
    transformer = run_symbolic_transformer(X, y, population_size=200, generations=10)

    print("Top symbolic factors:")
    for idx, expr in enumerate(transformer._best_programs):  # pylint: disable=protected-access
        print(f"[{idx}] {expr}")


if __name__ == "__main__":
    main()
