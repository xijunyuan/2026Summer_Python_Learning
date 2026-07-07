#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/03
# Author: Linsheng Han

import pandas as pd
import matplotlib.pyplot as plt

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

datas = pd.read_csv('data/Iris_0815.csv', index_col=[0])

datas.info()
print(f'数据集前五行信息：\n{datas.head()}')
print(f'数据集后五行信息：\n{datas.tail()}')
print(f'数据集统计信息：\n{datas.describe()}')

dup_row = datas.duplicated(subset=['SepalLength', 'SepalWidth', 'PetalLength', 'PetalWidth', 'Species'], keep='first')
dup_count = dup_row.sum()
datas_deldup = datas.drop_duplicates(keep='first')
datas_deldup.to_csv('DAY5/Iris_0815_deldup.csv')
print(f'已完成去重操作，共删除重复行{dup_count}行，去重后文件保存至DAY5/Iris_0815_deldup.csv')

df_data = pd.read_csv('DAY5/Iris_0815_deldup.csv', index_col=[0])

# 统计缺失值
print(f"数据集中缺失值总数：{df_data.isnull().sum().sum()}")
print("各行缺失值个数（前10行）：")
print(df_data.isnull().sum(axis=1).head(10))

# 按Species分组填充缺失值（同类均值）
iris_group = df_data.groupby('Species')
for species, group in iris_group:
    means = group.mean(numeric_only=True).to_dict()
    for col in ['SepalLength', 'SepalWidth', 'PetalLength', 'PetalWidth']:
        if col in means:
            df_data.loc[group.index, col] = group[col].fillna(means[col])
df_data.to_csv('DAY5/iris_fillna.csv')
print("缺失值已用同类均值填充，结果保存至DAY5/iris_fillna.csv")

# 重新读取填充后的数据（确保后续操作使用填充后的完整数据）
df_data = pd.read_csv('DAY5/iris_fillna.csv', index_col=[0])

# 绘制四个特征的箱线图
fig, axes = plt.subplots(2, 2)
fig.patch.set_visible(False)

plt.subplot(221)
plt.boxplot(df_data['SepalLength'], labels=['花萼长度'])
plt.subplot(222)
plt.boxplot(df_data['SepalWidth'], labels=['花萼宽度'])
plt.subplot(223)
plt.boxplot(df_data['PetalLength'], labels=['花瓣长度'])
plt.subplot(224)
plt.boxplot(df_data['PetalWidth'], labels=['花瓣宽度'])
plt.subplots_adjust(wspace=0.2, hspace=0.25)

# 对四个连续特征分别计算IQR，并筛选正常数据
cols = ['SepalLength', 'SepalWidth', 'PetalLength', 'PetalWidth']
mask = pd.Series(True, index=df_data.index)  # 关键修改：使用与df_data相同的索引

for col in cols:
    q1 = df_data[col].quantile(0.25)
    q3 = df_data[col].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    mask &= (df_data[col] >= lower) & (df_data[col] <= upper)

# 应用掩码删除异常行
delabnormal_data = df_data[mask]

# 绘制删除异常值后花萼宽度的箱线图
delabnormal_data[['SepalWidth']].plot(kind='box', grid=False)

delabnormal_data.to_csv('DAY5/iris_delabnormal.csv')
print(f"异常值处理完成，共删除{len(df_data) - len(delabnormal_data)}行，结果保存至DAY5/iris_delabnormal.csv")

plt.tight_layout()
plt.show()