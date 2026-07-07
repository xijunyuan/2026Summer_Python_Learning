#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

columns = ['花萼长', '花萼宽', '花瓣长', '花瓣宽']
df = pd.read_csv('data/iris_hist.csv',
                  header=None)
df.columns = columns
print(df)
df.hist(bins=20)

plt.show()