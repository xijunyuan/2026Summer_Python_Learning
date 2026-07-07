#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han


import numpy as np
import random

arr = np.arange(1001,1023)
print(f'得到整数数组：{arr}')
random.shuffle(arr)
print(f'随机排列后的数组：{arr}')
for i in range(0, 3):
    print(f'第{i+1}次随机抽样结果：{np.random.choice(arr, size=5, replace=True)}')