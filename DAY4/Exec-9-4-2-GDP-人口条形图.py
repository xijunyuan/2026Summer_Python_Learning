#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import pandas as pd
import matplotlib.pyplot as plt

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

countries = ['中国', '美国', '俄罗斯', '法国', '英国']
items = ['GPD（万亿美元）', '人口（亿）', '面积（万平方公里）']
df = pd.read_csv('data/GDP_POP_2025.csv', 
                  index_col=[0],
                  usecols=['Country', 'GDP', 'Pop', 'Area'])
df.index = countries
df.columns = items
df.plot(kind='bar', title='2025年五常国家GDP、人口、面积条形图', style='3-', grid=True, rot=0)
plt.show()