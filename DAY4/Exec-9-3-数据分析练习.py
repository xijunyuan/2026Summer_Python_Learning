#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import pandas as pd

# 读取csv文件
datas = pd.read_csv('data/Iris-0625.csv',delimiter=',', index_col=[0])

# 输出前五行数据
pd_pcs = datas.iloc[0:5, :]
print(f'该文件的前五行数据为：\n{pd_pcs}')

# 按照SepalWidthCm大小倒排序，并输出排序结果
sorted_datas = datas.sort_values(by='SepalWidthCm', ascending=False)
print(f'按照 SepalWidthCm 值的大小倒排序后的结果是：\n{sorted_datas}')

# 输出各列的最大值、最小值、均值、中位数
for i in datas.columns:
    print(f'{i}列的最大值为：{datas[i].max()}')
    print(f'{i}列的最小值为：{datas[i].min()}')
    print(f'{i}列的平均值为：{datas[i].mean()}')
    print(f'{i}列的中位数为：{datas[i].median()}')
    print('----------------------------')

# 计算并输出各列之间的相关系数
r = datas.iloc[:, 1:5].corr(method='pearson')
print(r)

# 使用DataFrame对象的groupby按列Species的值分组，对各组进行计数，并求各组最大值、最小值、均值
grouped_datas = datas.iloc[:, 1:6].groupby(by='Species')
result = grouped_datas.agg(['max', 'min', 'mean'])
print(f'根据Species分组后的统计结果：\n{result}')