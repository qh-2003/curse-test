import pandas as pd

# 步骤1：创建数据表1 (Jan)
jan_data = {
    'date': ['2025-01-01', '2025-01-02', '2025-01-01'],
    'city': ['Beijing', 'Beijing', 'Shanghai'],
    'clicks': [100, 120, 80]
}
df_jan = pd.DataFrame(jan_data)

# 步骤2：创建数据表2 (Feb)
feb_data = {
    'date': ['2025-02-01', '2025-02-01'],
    'city': ['Beijing', 'Shenzhen'],
    'clicks': [150, 60],
    'device': ['mobile', 'desktop']
}
df_feb = pd.DataFrame(feb_data)

# 步骤3：按行纵向拼接，保留所有列，缺失值用NaN填充
result = pd.concat([df_jan, df_feb], ignore_index=True, sort=False)

# 输出结果
print(result)