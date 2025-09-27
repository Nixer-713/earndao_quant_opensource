def alignment(final_factor, ret):
    """Align factor and return series on the same index (将因子与收益序列对齐在相同索引)."""
    # Find common timestamps before computing net values (在计算净值前先找到共有时间戳)
    common_index = final_factor.index.intersection(ret.index)
    final_factor = final_factor.loc[common_index]
    ret = ret.loc[common_index]
    return final_factor, ret
