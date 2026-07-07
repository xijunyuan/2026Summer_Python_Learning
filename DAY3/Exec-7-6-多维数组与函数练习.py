#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han


import numpy as np

# 1.从scores.csv加载数据并输出到屏幕
scores = np.loadtxt('data/chengji.csv', delimiter=',', skiprows=1)
print(f'加载成绩单数据：\n{scores}')

# 2.输出各列最大值、最小值、均值、方差
for i in range(scores.shape[1]):
    print(f'第{i+1}列最大值：{np.max(scores[:,i])}')
    print(f'第{i+1}列最小值：{np.min(scores[:,i])}')
    print(f'第{i+1}列均值：{np.mean(scores[:,i])}')
    print(f'第{i+1}列方差：{np.var(scores[:,i])}')
    print('-----------------------------')

# 3.输出各行均值
for i in range(scores.shape[0]):
    print(f'第{i+1}行的均值为：{np.mean(scores[i,:])}')
print('-----------------------------')

# 4.第一列开方乘十，四舍五入取整，其余保持不变，输出调整后的成绩单
adjusted_scores = scores.copy()
adjusted_scores[:, 0] = np.round(np.sqrt(scores[:, 0]) * 10)
print(f'第一列开方乘十，四舍五入取整之后的成绩单：\n{adjusted_scores}')

# 5.将调整后的成绩单根据各行平均值从小到大排序，并将排序后的成绩单保存至csv文件
row_means = np.mean(adjusted_scores, axis=1)
sorted_indices = np.argsort(row_means)
ranked_scores = adjusted_scores[sorted_indices]
np.savetxt('data/ranked_scores.csv', ranked_scores, delimiter=',', fmt='%.2f')