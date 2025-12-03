from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# -------------------------- 1. 数据标准化（RFM特征尺度不一致） --------------------------
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm_df[['Recency', 'Frequency', 'Monetary']])
rfm_scaled_df = pd.DataFrame(rfm_scaled, columns=['Recency_Scaled', 'Frequency_Scaled', 'Monetary_Scaled'])

# -------------------------- 2. 确定最优K值（肘部法则） --------------------------
inertia = []
k_range = range(2, 6)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    inertia.append(kmeans.inertia_)

# 肘部图可视化
plt.figure(figsize=(8, 4))
plt.plot(k_range, inertia, 'bo-')
plt.xlabel('聚类数量K')
plt.ylabel('惯性（Inertia）')
plt.title("图2-1 K-Means肘部法则图", fontsize=12)
plt.grid(True)
plt.savefig('../output/kmeans_elbow.png', dpi=300)
plt.close()

# 选择K=3（题目要求至少3类）
k = 3
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
rfm_df['Cluster'] = kmeans.fit_predict(rfm_scaled)

# -------------------------- 3. 聚类结果可视化（3D散点图+雷达图） --------------------------
# 3D散点图
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
colors = ['red', 'blue', 'green']
labels = ['Cluster 0', 'Cluster 1', 'Cluster 2']

for i in range(k):
    cluster_data = rfm_df[rfm_df['Cluster'] == i]
    ax.scatter(cluster_data['Recency'], cluster_data['Frequency'], cluster_data['Monetary'],
               c=colors[i], label=labels[i], alpha=0.6)

ax.set_xlabel('Recency（最近购买天数）')
ax.set_ylabel('Frequency（购买订单数）')
ax.set_zlabel('Monetary（总消费金额）')
ax.set_title("图2-2 RFM聚类3D散点图", fontsize=12)
plt.legend()
plt.savefig('../output/kmeans_3d_scatter.png', dpi=300)
plt.close()

# 雷达图（聚类中心标准化后）
cluster_centers = scaler.inverse_transform(kmeans.cluster_centers_)  # 还原为原始尺度
features = ['Recency', 'Frequency', 'Monetary']
angles = np.linspace(0, 2*np.pi, len(features), endpoint=False).tolist()
angles += angles[:1]  # 闭合雷达图

fig, ax = plt.figure(figsize=(8, 8)), plt.subplot(111, polar=True)
for i in range(k):
    values = cluster_centers[i].tolist()
    values += values[:1]  # 闭合
    ax.plot(angles, values, label=f'Cluster {i}', linewidth=2)
    ax.fill(angles, values, alpha=0.25)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(features)
ax.set_title("图2-3 RFM聚类雷达图", fontsize=12, pad=20)
plt.legend(loc='upper right')
plt.savefig('../output/kmeans_radar.png', dpi=300)
plt.close()

# -------------------------- 4. 用户分群定义（基于聚类中心特征） --------------------------
cluster_profiles = rfm_df.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean().reset_index()
cluster_profiles['User_Label'] = [
    '高价值活跃用户',  # Cluster 0：Recency小（近）、Frequency大、Monetary大
    '一般价值稳定用户',  # Cluster 1：Recency中等、Frequency中等、Monetary中等
    '低价值流失风险用户'  # Cluster 2：Recency大（远）、Frequency小、Monetary小
]
print("用户分群定义：")
print(cluster_profiles[['Cluster', 'User_Label', 'Recency', 'Frequency', 'Monetary']])

# 保存分群结果
rfm_df_with_label = pd.merge(rfm_df, cluster_profiles[['Cluster', 'User_Label']], on='Cluster', how='left')
rfm_df_with_label.to_csv('../output/user_clusters.csv', index=False, encoding='utf-8-sig')
print("用户分群结果已保存至 ../output/user_clusters.csv")