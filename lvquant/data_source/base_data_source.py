"""
定义所有数据源必须遵循的统一接口。
"""
from abc import ABC, abstractmethod
from typing import List
import pandas as pd

class BaseDataSource(ABC):
    """
    数据源抽象基类。

    强制所有具体的数据源实现获取K线数据和获取股票列表的核心功能。
    """

    @abstractmethod
    def get_kline(self, stock_code: str, start_date: str, end_date: str) -> pd.DataFrame:
        """
        获取指定股票在某时间段内的K线数据。

        :param stock_code: 股票代码
        :param start_date: 开始日期 (e.g., "2023-01-01")
        :param end_date: 结束日期 (e.g., "2023-12-31")
        :return: 一个包含标准OHLCV数据的pandas DataFrame。
                 必须包含以下列: ['date', 'open', 'high', 'low', 'close', 'volume']
        """
        pass

    @abstractmethod
    def get_stock_list(self, market: str = "all") -> List[str]:
        """
        获取指定市场的股票列表。

        :param market: 市场标识 (e.g., "all", "板块A")
        :return: 一个包含股票代码的字符串列表。
        """
        pass