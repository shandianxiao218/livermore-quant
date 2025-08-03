import pandas as pd

def calculate_ma(df: pd.DataFrame, window: int) -> pd.DataFrame:
    """
    计算给定DataFrame的简单移动平均线(SMA)。

    :param df: 包含'close'列的pandas DataFrame。
    :param window: 移动平均的窗口大小。
    :return: 带有新列 'ma_{window}' 的原始DataFrame。
    """
    column_name = f'ma_{window}'
    df[column_name] = df['close'].rolling(window=window).mean()
    return df