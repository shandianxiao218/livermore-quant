"""
存放所有策略参数，实现参数与逻辑的分离。
"""

# --- 阶段一：市场择时 ---
# 用于判断行业板块趋势的关键均线周期
MARKET_TIMING_MA_PERIOD: int = 60

# --- 阶段二：个股筛选 ---
# 定义“长期盘整”所需的最小交易日数量
CONSOLIDATION_PERIOD: int = 60
# 定义新股过滤的最小上市天数 (约等于一年)
MIN_LISTING_DAYS: int = 250

# --- 阶段三：入场信号 ---
# 定义成交量“显著放大”的倍数阈值
VOLUME_SPIKE_THRESHOLD: float = 2.0

# --- 阶段五：持仓管理 ---
# 固定止损线的百分比
STOP_LOSS_PCT: float = 0.10  # -10%
# 用于趋势跟踪的移动止盈均线周期
TRAILING_STOP_MA_PERIOD: int = 20