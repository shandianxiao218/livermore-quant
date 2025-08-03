import pandas as pd
import pytest
from lvquant.utils.technical_indicators import calculate_ma

def test_calculate_ma():
    """
    测试 calculate_ma 函数能否正确计算简单移动平均线。
    """
    # 1. 准备测试数据
    data = {
        'close': [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
    }
    df = pd.DataFrame(data)
    
    # 2. 调用被测试的函数
    # 我们期望计算5日移动平均线
    result_df = calculate_ma(df, window=5)
    
    # 3. 断言结果是否符合预期
    # 均线的第一个非空值应该在第5个位置（索引为4）
    # (10+11+12+13+14)/5 = 12.0
    expected_ma_value = 12.0
    
    # 检查列名是否正确
    assert 'ma_5' in result_df.columns
    # 检查计算值是否精确
    assert result_df['ma_5'].iloc[4] == pytest.approx(expected_ma_value)
    # 检查最后一个值是否正确
    # (15+16+17+18+19)/5 = 17.0
    assert result_df['ma_5'].iloc[-1] == pytest.approx(17.0)
    # 检查前4个值是否为NaN
    assert pd.isna(result_df['ma_5'].iloc[3])
