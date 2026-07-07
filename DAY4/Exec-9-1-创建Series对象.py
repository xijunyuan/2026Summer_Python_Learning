#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import numpy as np
import pandas as pd

x = [5, 3, 9, 1, 8, 7,]
index_x = ['j', 'b', 'c', 'd', 'e', 'f']

y = [2, 1, 5, 3, 4, 6]
index_y = ['a', 'b', 'c', 'd', 'e', 'f']

# 创建Series对象
s_1 = pd.Series(data=x, index=index_x)
s_2 = pd.Series(data=y, index=index_y)

print(f'计算结果为z =\n{np.sin(s_1) + np.cos(s_2)}')