#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han


import numpy as np
arr = np.array([[8, 3, 2, 5],
                [6, 21, 15, 8],
                [34, 16, 20, 30]])

# 计算每列的最大值和平均值
for i in range(arr.shape[1]):
    col_max = np.max(arr[:, i])
    col_mean = np.mean(arr[:, i])
    print(f"第{i+1}列的最大值为: {col_max}, 平均值为: {col_mean:.2f}")

# 按第二列的数值大小，对行进行排序
sorted_arr = arr[arr[:,1].argsort()]
print(f'按第二列数值大小排序过后的数组为：{sorted_arr}')

# 筛选出大于20的元素
filtered_arr = arr[arr > 20]
print(f'筛选出大于20的元素为：{filtered_arr}')