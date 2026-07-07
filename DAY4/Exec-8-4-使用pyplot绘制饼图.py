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
plt.title('2025年部分国家GDP饼状图')
GDP_data = np.array([18.54, 30.76, 2.80, 3.11, 3.70, 65.00])
country_ticks = ['中国','美国','俄罗斯','法国','英国','其他']
country_values = [0, 1, 2, 3, 4, 5]
explode_values = [0.1, 0, 0, 0, 0, 0]

# 专业坐标轴样式
# ax = plt.gca()
# ax.spines['right'].set_color('none')  # 移除右边轴线
# ax.spines['top'].set_color('none')    # 移除上边轴线
# ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
# ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 绘制图形
plt.pie(GDP_data,
        labels=country_ticks,
        labeldistance=1.1,
        autopct='%1.2f%%',
        pctdistance=0.7,
        explode=explode_values)

# 显示图形
plt.tight_layout()
plt.show()

# 保存图形
# plt.savefig('best.png', dpi=300, bbox_inches='tight')