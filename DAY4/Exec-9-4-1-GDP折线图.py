#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 读取数据文件
datas = pd.read_csv('data/GDP_2005_2025.csv')

x = datas['Year']
y1 = datas['China']
y2 = datas['USA']
y3 = datas['Russia']
y4 = datas['UK']
y5 = datas['France']

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
plt.figure(figsize=(12, 8), dpi=100)
plt.title('2005-2025年五常国家GDP折线图')
plt.xlabel('年份')
plt.ylabel('GDP（万亿美元）')

# 专业坐标轴样式
# ax = plt.gca()
# ax.spines['right'].set_color('none')  # 移除右边轴线
# ax.spines['top'].set_color('none')    # 移除上边轴线
# ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
# ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 绘制图形
plt.plot(x, y1, color='red', linewidth=1, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='中国')
plt.plot(x, y2, color='blue', linewidth=1, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='美国')
plt.plot(x, y3, color='green', linewidth=1, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='俄罗斯')
plt.plot(x, y4, color='black', linewidth=1, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='英国')
plt.plot(x, y5, color='purple', linewidth=1, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='法国')

plt.legend(loc='best')
plt.grid(True, alpha=0.3)

# 显示图形
plt.tight_layout()
plt.show()

# 保存图形
# plt.savefig('best.png', dpi=300, bbox_inches='tight')