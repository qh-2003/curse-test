import pandas as pd
import numpy as np

# 任务1: 处理水果字典
print("任务1: 处理水果字典")
print("=" * 30)

# 给定字典
fruits_dict = {'apple': 10, 'banana': 20, 'cherry': 30, 'date': 40}
print(f"原始字典: {fruits_dict}")

# 1.1 创建一个 Series，并将其按照字母顺序排列索引
fruits_series = pd.Series(fruits_dict)
fruits_series_sorted = fruits_series.sort_index()
print("\n1.1 按字母顺序排列索引后的Series:")
print(fruits_series_sorted)

# 1.2 对 Series 中的每个元素加上 5，并输出结果
fruits_plus_5 = fruits_series_sorted + 5
print("\n1.2 每个元素加上5后的结果:")
print(fruits_plus_5)

# 1.3 计算 Series 中所有值的平方，并输出新的 Series
fruits_squared = fruits_series_sorted ** 2
print("\n1.3 所有值的平方:")
print(fruits_squared)

# 任务2: 处理时间序列
print("\n\n任务2: 处理时间序列")
print("=" * 30)

# 给定时间序列，包含5天的数据，值分别为 [1, 2, NaN, 4, 5]
dates = pd.date_range('2023-01-01', periods=5, freq='D')
values = [1, 2, np.nan, 4, 5]
time_series = pd.Series(values, index=dates)
print("原始时间序列:")
print(time_series)

# 2.1 处理时间序列中的缺失值，通过前向填充的方式将其填充，并输出结果
ts_ffill = time_series.ffill()
print("\n2.1 前向填充后的结果:")
print(ts_ffill)

# 2.2 将该时间序列按周重采样，并计算每周的平均值
ts_weekly = time_series.resample('W').mean()
print("\n2.2 按周重采样后的平均值:")
print(ts_weekly)

# 2.3 使用后向填充的方法处理缺失值，并输出修改后的时间序列
ts_bfill = time_series.bfill()
print("\n2.3 后向填充后的结果:")
print(ts_bfill)