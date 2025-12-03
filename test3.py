from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# 加载糖尿病数据集
diabetes = load_diabetes()
# 选择 bmi 特征（特征索引为 2）
X = diabetes.data[:, [2]]
y = diabetes.target

# 拆分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 存储不同阶数模型的结果
results = []

# 遍历不同的阶数
for degree in [1, 2, 3, 4, 5]:
    # 生成多项式特征
    poly = PolynomialFeatures(degree=degree)
    X_train_poly = poly.fit_transform(X_train)
    X_test_poly = poly.transform(X_test)

    # 训练多项式回归模型
    model = LinearRegression()
    model.fit(X_train_poly, y_train)

    # 在测试集上进行预测
    y_pred = model.predict(X_test_poly)

    # 计算 R² 和 MSE
    r2 = r2_score(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)

    results.append({
        'degree': degree,
        'r2': r2,
        'mse': mse
    })

# 打印结果
print("阶数\tR²\t\t均方误差(MSE)")
for result in results:
    print(f"{result['degree']}\t{result['r2']:.4f}\t{result['mse']:.4f}")

# 找出表现最好的阶数（以 R² 为准）
best_degree = max(results, key=lambda x: x['r2'])['degree']
print(f"\n表现最好的模型阶数为：{best_degree}")