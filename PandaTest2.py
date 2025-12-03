import pandas as pd
import numpy as np

# 设置随机种子以确保结果可重现
np.random.seed(42)

# 生成模拟销售数据
cities = ["北京", "上海", "广州"]
data_size = 20  # 生成20条记录

# 随机生成城市、销售额和员工数据
city_data = np.random.choice(cities, size=data_size)
sales_data = np.random.randint(50, 201, size=data_size)  # 50-200之间的整数
employee_data = [f"员工{i:02d}" for i in range(1, data_size + 1)]

# 创建DataFrame
df = pd.DataFrame({
    'city': city_data,
    'sales': sales_data,
    'employee': employee_data
})

print("原始销售数据表:")
print(df)
print("\n" + "="*50)

# 问题1: 将数据按照城市city进行分组，计算每个城市的销售总额和平均销售额，并输出结果
print("问题1: 每个城市的销售总额和平均销售额")
city_stats = df.groupby('city')['sales'].agg(['sum', 'mean']).reset_index()
city_stats.columns = ['city', 'total_sales', 'average_sales']
print(city_stats)
print("\n" + "="*50)

# 问题2: 为每位销售人员新增一列城市平均销售额，并计算该销售人员的销售额与其所在城市平均销售额的差值
print("问题2: 销售人员数据及与城市平均销售额的差值")

# 为每个城市计算平均销售额
city_mean_sales = df.groupby('city')['sales'].mean()

# 为每位销售人员添加城市平均销售额列
df['city_average'] = df['city'].map(city_mean_sales)

# 计算销售人员销售额与城市平均销售额的差值
df['difference'] = df['sales'] - df['city_average']

print(df)
print("\n" + "="*50)

# 问题3: 筛选出销售额高于城市平均值的员工，输出他们的姓名、所在城市和销售额
print("问题3: 销售额高于城市平均值的员工")

# 筛选销售额高于城市平均值的员工
above_average = df[df['sales'] > df['city_average']]

# 输出所需信息
result = above_average[['employee', 'city', 'sales']]
print(result)