import numpy as np
import pandas as pd


def cal_sharp(net_values: np.ndarray) -> float:
    """Calculate annualised Sharpe ratio with daily assumption (按日频假设计算年化夏普比率)."""
    risk_free_rate = 0.03  # Annual risk-free rate assumption (假设的年化无风险收益)
    trading_days = 252  # Trading days per year (每年交易日数量)

    returns = np.diff(net_values) / net_values[:-1]
    mean_return = np.mean(returns)
    excess_return = mean_return - (risk_free_rate / trading_days)
    std_dev = np.std(returns, ddof=1)

    sharpe_ratio = (excess_return * np.sqrt(trading_days)) / std_dev
    return sharpe_ratio


def cal_sharp_random(
    net_values: np.ndarray,
    period_minutes: int = 15,
    trading_hours: int = 6,
) -> float:
    """Sharpe ratio under intraday sampling frequency (根据日内频率计算夏普比率)."""
    risk_free_rate = 0.03  # Annual risk-free rate (年化无风险收益率)
    periods_per_day = (trading_hours * 60) // period_minutes  # Observations per day (每日观测次数)
    trading_days = 252
    annual_factor = np.sqrt(periods_per_day * trading_days)

    returns = np.diff(net_values) / net_values[:-1]
    if len(returns) == 0:
        return np.nan

    mean_return = np.mean(returns)
    std_dev = np.std(returns, ddof=1)
    if std_dev == 0:
        return np.nan

    annualized_mean_return = mean_return * periods_per_day
    annualized_std_dev = std_dev * annual_factor
    excess_return = annualized_mean_return - risk_free_rate
    sharpe_ratio = excess_return / annualized_std_dev
    return sharpe_ratio


def calculate_sharpe_ratio_corrected(
    net_values: np.ndarray,
    period_minutes: int,
    trading_hours: int = 24,
) -> float:
    """Sharpe ratio with generic period length correction (带通用时间校正的夏普比率)."""
    returns = pd.Series(net_values).pct_change().dropna()
    if len(returns) < 2 or period_minutes == 0:
        return np.nan

    periods_per_day = (trading_hours * 60) / period_minutes
    trading_days = 365
    annual_factor = np.sqrt(periods_per_day * trading_days)

    mean_return_periodic = returns.mean()
    std_dev_periodic = returns.std(ddof=1)
    if std_dev_periodic == 0:
        return np.inf if mean_return_periodic > 0 else 0.0

    annual_risk_free_rate = 0.03
    risk_free_rate_periodic = annual_risk_free_rate / (periods_per_day * trading_days)
    excess_return_periodic = mean_return_periodic - risk_free_rate_periodic
    sharpe_ratio_periodic = excess_return_periodic / std_dev_periodic
    annualized_sharpe_ratio = sharpe_ratio_periodic * annual_factor
    return annualized_sharpe_ratio


def calculate_calmar_ratio(net_value: pd.Series, periods_per_year: int = 365 * 24) -> float:
    """Calmar ratio: annual return divided by max drawdown (Calmar 比率：年化收益除以最大回撤)."""
    returns = net_value.pct_change().dropna()
    total_return = net_value.iloc[-1] / net_value.iloc[0] - 1
    years = len(net_value) / periods_per_year
    annual_return = (1 + total_return) ** (1 / years) - 1

    peak = net_value.cummax()
    drawdown = (net_value - peak) / peak
    max_drawdown = drawdown.min()

    if max_drawdown == 0:
        return np.nan
    return annual_return / abs(max_drawdown)


def calculate_annualized_return(net_value: pd.Series, periods_per_year: int = 365 * 24) -> float:
    """Compute annualised geometric return (计算年化几何收益率)."""
    if len(net_value) < 2:
        return 0.0

    num_years = len(net_value) / periods_per_year
    if num_years == 0:
        return 0.0

    total_return_factor = net_value.iloc[-1] / net_value.iloc[0]
    annualized_return = total_return_factor ** (1 / num_years) - 1
    return annualized_return


def calc_simple_annual_return(net_value: pd.Series, periods_per_year: int = 365) -> float:
    """Calculate simple annual return via average (通过算术平均方式计算年化收益)."""
    if len(net_value) < 2:
        return 0.0

    num_years = len(net_value) / periods_per_year
    if num_years == 0:
        return 0.0

    total_return = (net_value.iloc[-1] - net_value.iloc[0]) / net_value.iloc[0]
    simple_annual_return = total_return / num_years
    return simple_annual_return
