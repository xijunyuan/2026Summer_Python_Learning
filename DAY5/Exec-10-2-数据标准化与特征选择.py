#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/03
# Author: Linsheng Han

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.preprocessing import StandardScaler

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 读取数据
df = pd.read_csv('DAY5/iris_delabnormal.csv', index_col=[0])

# 定义特征列和标签列
feature_cols = ['SepalLength', 'SepalWidth', 'PetalLength', 'PetalWidth']
target_col = 'Species'

# 提取特征和标签
X = df[feature_cols]
y = df[target_col]

# 标准化特征
scaler = StandardScaler()
X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=feature_cols, index=df.index)

# 计算相关系数矩阵
corr_matrix = X_scaled.corr(method='pearson')
print("特征相关系数矩阵：")
print(corr_matrix)

# 绘制热力图
plt.figure(figsize=(6, 5))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', square=True,
            linewidths=0.5, cbar_kws={"shrink": 0.8})
plt.title('特征相关系数热力图')
plt.tight_layout()
plt.show()

# 特征选择：若两个特征相关系数 > 0.95，则保留其中一个
# 我们创建一个集合来存储要保留的特征
selected_features = []
# 标记要删除的特征
drop_features = set()
n = len(feature_cols)
for i in range(n):
    for j in range(i+1, n):
        col_i = feature_cols[i]
        col_j = feature_cols[j]
        if abs(corr_matrix.loc[col_i, col_j]) > 0.95:
            # 删除后一个特征（即保留前一个）
            drop_features.add(col_j)

# 保留未在删除集合中的特征
selected_features = [col for col in feature_cols if col not in drop_features]

print(f"原始特征: {feature_cols}")
print(f"保留的特征: {selected_features}")
print(f"删除的特征: {list(drop_features)}")

# 构建最终数据集：选中的标准化特征 + 标签列（Species）
X_selected = X_scaled[selected_features]
result_df = pd.concat([X_selected, y], axis=1)

# 保存结果
result_df.to_csv('DAY5/iris_selected.csv')
print("特征选择后的数据已保存至 DAY5/iris_selected.csv")