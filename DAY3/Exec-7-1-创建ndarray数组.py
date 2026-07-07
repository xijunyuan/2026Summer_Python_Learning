#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han


import numpy as np

# 1.创建数组并输出各种属性
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f'二维数组的秩：{np.linalg.matrix_rank(matrix)}\n\
        二维数组的形状：{matrix.shape}\
        二维数组的转置：\n{matrix.T}\
        数据类型：{matrix.dtype}\
        数组的大小：{matrix.size}\
        元素数：{matrix.ndim}')

# 2.创建ndarray数组，包含12元素，确定取值区间和补偿，输出数组数据类型和形状
array = np.arange(12)
print(f'一维数组的数据类型：{array.dtype}\
        数组的形状：{array.shape}')

# 3.使用linspace函数创建包含20个元素的ndarray数组，确定取值范围，数据类型为float
linspace_array = np.linspace(0, 1, 20, dtype=float)
print(f'linspace数组的数据类型：{linspace_array.dtype}\
        数组的形状：{linspace_array.shape}')
print(linspace_array)

# 4.使用full函数创建6*7数组，值全为5
full_array = np.full((6, 7), 5)
print(f'full数组的数据类型：{full_array.dtype}\
        数组的形状：{full_array.shape}')