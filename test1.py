# 导入所需库
from sklearn.datasets import fetch_california_housing
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# 1. 加载数据集并展示前5行数据
california = fetch_california_housing()
df = pd.DataFrame(california.data, columns=california.feature_names)
df['MedHouseVal'] = california.target  # 添加目标变量（房屋中位价格）
print("前5行数据：")
print(df.head())
print("\n" + "-"*50 + "\n")  # 分隔线

# 2. 拆分数据集、建立模型并评估
X = california.data  # 特征变量
y = california.target  # 目标变量

# 拆分训练集(80%)和测试集(20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 建立并训练多元线性回归模型
model = LinearRegression()
model.fit(X_train, y_train)

# 模型预测与评估
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
print(f"测试集R²评分：{r2:.4f}")
print(f"测试集均方误差(MSE)：{mse:.4f}")
print("\n" + "-"*50 + "\n")  # 分隔线

# 3. 输出回归系数并解释自变量影响
print("各特征的回归系数：")
for feature, coef in zip(california.feature_names, model.coef_):
    print(f"{feature}: {coef:.6f}")

# 解释两个关键自变量的影响
print("\n自变量对房价的影响解释：")
# 平均每户人数(AveOccup)的影响
avg_occup_idx = california.feature_names.index('AveOccup')
avg_occup_coef = model.coef_[avg_occup_idx]
if avg_occup_coef > 0:
    print("'AveOccup'（平均每户人数）：系数为正，表明在其他条件不变时，平均每户人数越多，房屋中位价格倾向于越高。")
else:
    print("'AveOccup'（平均每户人数）：系数为负，表明在其他条件不变时，平均每户人数越多，房屋中位价格倾向于越低。")

# 街区人口数(Population)的影响
pop_idx = california.feature_names.index('Population')
pop_coef = model.coef_[pop_idx]
if pop_coef > 0:
    print("'Population'（街区人口数）：系数为正，表明在其他条件不变时，街区人口越多，房屋中位价格倾向于越高。")
else:
    print("'Population'（街区人口数）：系数为负，表明在其他条件不变时，街区人口越多，房屋中位价格倾向于越低。")