#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import numpy as np
import matplotlib.pyplot as plt

peopleNum = np.array([14.05, 3.42, 1.46, 0.67, 0.69])
x_values = [0, 1, 2, 3, 4]
x_ticks = ['中国', '美国', '俄罗斯', '法国', '英国']

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
plt.figure(figsize=(10, 6), dpi=100)
plt.bar(x_values, peopleNum, color='blue', alpha=0.7, width=0.5)
plt.title('部分国家人口条形图', fontsize=16, color='black', fontweight='bold', loc='center', pad=20)
plt.xlabel('国别', fontsize=12, color='black', fontweight='bold', loc='center', labelpad=10)
plt.ylabel('人口数量（亿）', fontsize=12, color='black', fontweight='bold', loc='center', labelpad=10)
plt.xticks(x_values, x_ticks, fontsize=10, color='black', rotation=0)

# 专业坐标轴样式
# ax = plt.gca()
# ax.spines['right'].set_color('none')  # 移除右边轴线
# ax.spines['top'].set_color('none')    # 移除上边轴线
# ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
# ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 示例数据


# 绘制图形
for x, y in enumerate(peopleNum):
    plt.text(x, y+0.2, f'{y:.2f}', ha='center')
plt.grid(True, alpha=0.3)

# 显示图形
plt.tight_layout()
plt.show()

# 保存图形
# plt.savefig('best.png', dpi=300, bbox_inches='tight')