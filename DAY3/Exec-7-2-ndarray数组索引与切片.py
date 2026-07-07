#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han

import numpy as np

linspace_array = np.linspace(0, 30, 30, dtype=int)

# 将数组变形为10 * 3数组
num_arr = linspace_array.reshape(10, 3)

# 由num_arr第7行至第9行组成数组切片
arr_1 = num_arr[6:9, :]

# 由num_arr奇数行、第2至3列元素构成一个二维数组切片
arr_2 = num_arr[1::2, 1:3]

# 获取num_arr中大于10的元素构成一个数组
arr_3 = num_arr[num_arr > 10]

# 获取num_arr中第2 5 8行，第2-3列组成的数组
arr_4 = num_arr[[2, 5, 8], 1:3]

print(f'变形后的数组：{num_arr}\n\
        第一个数组：{arr_1}\n\
        第二个数组：{arr_2}\n\
        第三个数组：{arr_3}\n\
        第四个数组：{arr_4}')