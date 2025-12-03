import pandas as pd
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 1. 加载乳腺癌数据集
data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

# 2. 划分训练集和测试集（固定随机种子）
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. 数据预处理：标准化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. 超参数调优：使用 GridSearchCV
param_grid = {
    'C': [0.01, 0.1, 1, 10, 100],
    'penalty': ['l1', 'l2'],
    'solver': ['liblinear'],  # 使用liblinear求解器避免收敛问题
    'max_iter': [3000]  # 增加迭代次数以避免收敛警告
}

# 注意：L1 和 L2 正则化的选择会影响求解器
# L1 正则化用于特征选择，L2 正则化用于防止过拟合
# 这里我们同时尝试两种正则化方式

grid_search = GridSearchCV(
    LogisticRegression(random_state=42),
    param_grid,
    cv=5,
    scoring='accuracy',
    n_jobs=-1
)

# 在训练集上进行超参数搜索
grid_search.fit(X_train_scaled, y_train)

# 输出最佳参数
print("=== 最佳超参数 ===")
print(grid_search.best_params_)

# 5. 使用最佳模型进行交叉验证评估
best_model = grid_search.best_estimator_
cv_scores = cross_val_score(best_model, X_train_scaled, y_train, cv=5, scoring='accuracy')

print("\n=== 交叉验证性能指标 ===")
print(f"交叉验证准确率（均值 ± 标准差）: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
print(f"训练集准确率: {best_model.score(X_train_scaled, y_train):.4f}")

# 6. 在测试集上评估模型
y_pred = best_model.predict(X_test_scaled)
print("\n=== 测试集性能报告 ===")
print(classification_report(y_test, y_pred, target_names=data.target_names))

# 7. 可视化混淆矩阵
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=data.target_names, yticklabels=data.target_names)
plt.title('Confusion Matrix')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.savefig('confusion_matrix.png')  # 保存图像而不是直接显示
plt.close()  # 关闭图像以释放内存

# 8. 输出最终模型的性能
print("\n=== 最终模型性能总结 ===")
print(f"测试集准确率: {best_model.score(X_test_scaled, y_test):.4f}")

print("\n混淆矩阵已保存为 'confusion_matrix.png'")