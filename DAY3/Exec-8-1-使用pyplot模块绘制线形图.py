#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han

import matplotlib.pyplot as plt
import numpy as np

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
plt.figure(figsize=(8, 6), dpi=100)
plt.title('线形图', fontproperties='FangSong', fontsize=14)
plt.xlabel('弧度',fontproperties='FangSong', fontsize=14)
plt.ylabel('正弦',fontproperties='FangSong', fontsize=14)

# 专业坐标轴样式
ax = plt.gca()
ax.spines['right'].set_color('none')  # 移除右边轴线
ax.spines['top'].set_color('none')    # 移除上边轴线
ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 设置x轴刻度值
plt.xticks(np.arange(-2 * np.pi, 2 * np.pi + 1, np.pi / 2),
           [r'$-2\pi$', r'$-\frac{3\pi}{2}$', r'$-\pi$', r'$-\frac{\pi}{2}$', 
            r'$0$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'])

# 示例数据
x = np.arange(-2 * np.pi, 2 * np.pi, 0.01)
y1 = np.sin(2 * x) / x
y2 = np.sin(3 * x) / x

# 绘制图形
plt.plot(x, y1, color='red', linewidth=0.5, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='y = sin(2x)/x')
plt.plot(x, y2, color='green', linewidth=0.5, linestyle='-', 
         markerfacecolor='blue', markeredgecolor='yellow', 
         markersize=2, label='y = sin(3x)/x')
plt.legend(loc='best')
plt.grid(True, alpha=0.3)

# 显示图形
plt.tight_layout()
plt.show()

# 保存图形
# plt.savefig('best.png', dpi=300, bbox_inches='tight')