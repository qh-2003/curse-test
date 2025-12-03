from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.preprocessing import StandardScaler
import shap
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------- 1. 定义复购标签（30天内是否复购） --------------------------
# 每个用户的最后购买日期
user_last_purchase = df_clean.groupby('CustomerID')['InvoiceDate'].max().reset_index()
user_last_purchase.columns = ['CustomerID', 'Last_Purchase_Date']

# 复购标签：最后购买日期 +30天 仍在数据集时间范围内 → 1（复购），否则0
user_last_purchase['Repurchase'] = (user_last_purchase['Last_Purchase_Date'] + timedelta(days=30) >= max_date).astype(int)

# 合并特征和标签
model_data = pd.merge(user_features, user_last_purchase[['CustomerID', 'Repurchase']], on='CustomerID', how='left')
print(f"复购样本分布：\n{model_data['Repurchase'].value_counts(normalize=True).round(3)}")

# -------------------------- 2. 数据划分与标准化 --------------------------
X = model_data[['Recency', 'Frequency', 'Monetary', 'Morning_Ratio', 'Night_Ratio']]
y = model_data['Repurchase']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

# 标准化特征
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -------------------------- 3. 模型对比（3种算法） --------------------------
models = {
    '逻辑回归': LogisticRegression(random_state=42, max_iter=1000),
    '决策树': DecisionTreeClassifier(random_state=42, max_depth=5),
    '随机森林': RandomForestClassifier(random_state=42, n_estimators=100)
}

# 训练并评估模型（F1-score）
f1_scores = {}
for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    f1 = f1_score(y_test, y_pred)
    f1_scores[name] = f1
    print(f"\n{name}模型评估报告：")
    print(classification_report(y_test, y_pred))

# 选择F1-score最高的模型（通常随机森林表现更优）
best_model_name = max(f1_scores, key=f1_scores.get)
best_model = models[best_model_name]
print(f"\n最优模型：{best_model_name}，F1-score：{f1_scores[best_model_name]:.3f}")

# -------------------------- 4. 特征重要性分析（SHAP值） --------------------------
if best_model_name == '随机森林':
    explainer = shap.TreeExplainer(best_model)
    shap_values = explainer.shap_values(X_test_scaled)
    # 计算平均绝对SHAP值（特征重要性）
    shap_importance = pd.DataFrame({
        'Feature': X.columns,
        'SHAP_Importance': np.mean(np.abs(shap_values[1]), axis=0)  # 正类（复购）的SHAP值
    }).sort_values('SHAP_Importance', ascending=False)

    # 可视化特征重要性
    plt.figure(figsize=(10, 6))
    sns.barplot(x='SHAP_Importance', y='Feature', data=shap_importance)
    plt.title("图3-1 特征重要性排名（SHAP值）", fontsize=12)
    plt.xlabel("平均绝对SHAP值")
    plt.tight_layout()
    plt.savefig('../output/feature_importance.png', dpi=300)
    plt.close()
    print("\n特征重要性排名：")
    print(shap_importance)

# -------------------------- 5. 混淆矩阵可视化 --------------------------
y_pred_best = best_model.predict(X_test_scaled)
cm = confusion_matrix(y_test, y_pred_best)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['未复购', '复购'],
            yticklabels=['未复购', '复购'])
plt.xlabel('预测标签')
plt.ylabel('真实标签')
plt.title(f"图3-2 {best_model_name}模型混淆矩阵（测试集）", fontsize=12)
plt.tight_layout()
plt.savefig('../output/confusion_matrix.png', dpi=300)
plt.close()

# -------------------------- 6. 保存预测结果 --------------------------
model_data['Predicted_Repurchase'] = best_model.predict(scaler.transform(X))
model_data[['CustomerID', 'Repurchase', 'Predicted_Repurchase'] + X.columns.tolist()].to_csv(
    '../output/repurchase_prediction.csv', index=False, encoding='utf-8-sig'
)
print("复购预测结果已保存至 ../output/repurchase_prediction.csv")