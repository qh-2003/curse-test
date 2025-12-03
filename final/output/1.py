from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import matplotlib.pyplot as plt
import seaborn as sns
df_clean['StockCode'] = df_clean['StockCode'].astype(str)  # 统一为字符串类型，解决类型比较错误
# -------------------------- 1. 构建事务数据（每个订单的商品集合） --------------------------
# 按订单分组，获取每个订单的商品列表（去重）
transactions = df_clean.groupby('InvoiceNo')['StockCode'].apply(list).tolist()

# 转换为One-Hot编码（事务矩阵）
te = TransactionEncoder()
te_matrix = te.fit_transform(transactions)
trans_df = pd.DataFrame(te_matrix, columns=te.columns_)

# -------------------------- 2. Apriori挖掘频繁项集（最小支持度0.01） --------------------------
frequent_itemsets = apriori(trans_df, min_support=0.01, use_colnames=True)
print(f"频繁项集数量：{len(frequent_itemsets)}")
print("Top10频繁项集：")
print(frequent_itemsets.nlargest(10, 'support'))

# -------------------------- 3. 生成强关联规则（按置信度排序） --------------------------
rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.5)
# 取前5条强关联规则（按置信度降序）
top5_rules = rules.nlargest(5, 'confidence')[['antecedents', 'consequents', 'support', 'confidence', 'lift']]
print("\n前5条强关联规则：")
for idx, row in top5_rules.iterrows():
    print(f"规则{idx+1}：{list(row['antecedents'])} → {list(row['consequents'])} "
          f"（支持度：{row['support']:.3f}，置信度：{row['confidence']:.3f}，提升度：{row['lift']:.3f}）")

# -------------------------- 4. 频繁项集可视化（热力图） --------------------------
# 选择支持度Top10的频繁项集（2项集）
two_itemsets = frequent_itemsets[frequent_itemsets['itemsets'].apply(len) == 2].nlargest(10, 'support')
# 转换为热力图数据格式
item_pairs = [f"{list(x)[0]}-{list(x)[1]}" for x in two_itemsets['itemsets']]
support_values = two_itemsets['support'].values

plt.figure(figsize=(12, 6))
sns.heatmap([support_values], annot=True, xticklabels=item_pairs, yticklabels=['支持度'], cmap='YlOrRd')
plt.title("图1-1 频繁项集（2项）支持度热力图", fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('../output/frequent_itemsets_heatmap.png', dpi=300)
plt.close()
print("关联规则可视化图已保存至 ../output/frequent_itemsets_heatmap.png")

# -------------------------- 5. 保存关联规则结果 --------------------------
top5_rules.to_csv('../output/top5_association_rules.csv', index=False, encoding='utf-8-sig')