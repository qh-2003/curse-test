import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体和解决负号显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 指定默认字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号“-”显示为方块的问题

# 随机生成成绩数据，这里生成 100 个 0 到 100 之间的随机数
scores = np.random.randint(low=0, high=101, size=100)

# 定义分数段的区间，这里分成 0-20、20-40、40-60、60-80、80-100 这几个分数段
bins = [0, 20, 40, 60, 80, 100]

# 定义不同的颜色，用于不同的柱状条
colors = ['red', 'green', 'blue', 'yellow', 'purple']

# 绘制直方图，使用不同颜色的柱状条
n, bins_edges, patches = plt.hist(scores, bins=bins, edgecolor='black')

# 为每个柱子设置不同的颜色
for i, patch in enumerate(patches):
    patch.set_facecolor(colors[i])
# 设置标题
plt.title('成绩分布直方图')
# 设置横轴和纵轴标签
plt.xlabel('分数段')
plt.ylabel('人数')
# 显示图形
plt.show()