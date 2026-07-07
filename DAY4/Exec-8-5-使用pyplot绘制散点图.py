#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import matplotlib.pyplot as plt
import numpy as np

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
plt.figure(figsize=(10, 6), dpi=100)
plt.title('花瓣长度-宽度散点图')
plt.xlabel('花瓣长度')
plt.ylabel('花瓣宽度')

# 专业坐标轴样式
# ax = plt.gca()
# ax.spines['right'].set_color('none')  # 移除右边轴线
# ax.spines['top'].set_color('none')    # 移除上边轴线
# ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
# ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 绘制图形
flower_data = np.loadtxt('data/iris_scatter.csv',delimiter=',')
x = flower_data[:, 2]
y = flower_data[:, 3]
plt.scatter(x, y, color='blue', s=10)
plt.grid(True, alpha=0.3, linestyle='--')

# 显示图形
plt.tight_layout()
plt.show()

# 保存图形
# plt.savefig('best.png', dpi=300, bbox_inches='tight')