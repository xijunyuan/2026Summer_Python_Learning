#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import numpy as np
import matplotlib.pyplot as plt

flower_data = np.loadtxt('data/iris_scatter.csv', delimiter=',')

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
plt.figure(figsize=(10, 6), dpi=100)

# 绘制四幅子图
subplot1 = plt.subplot(2, 2, 1)
subplot2 = plt.subplot(2, 2, 2)
subplot3 = plt.subplot(2, 2, 3)
subplot4 = plt.subplot(2, 2, 4)

# 第一幅子图，列表第一列数据，花萼长度，直方图
n1, bins1, patches1 = subplot1.hist(flower_data[:, 0], bins=20, color='blue', alpha=0.7)
subplot1.set_title('花萼长度直方图')
subplot1.set_xlabel('花萼长度')
subplot1.set_ylabel('频数')
subplot1.grid(True, alpha=0.3, linestyle='--')

# 第二幅组图，列表第二列数据，花萼宽度，直方图
n2, bins2, patches2 = subplot2.hist(flower_data[:, 1], bins=20, color='green', alpha=0.7)
subplot2.set_title('花萼宽度直方图')
subplot2.set_xlabel('花萼宽度')
subplot2.set_ylabel('频数')
subplot2.grid(True, alpha=0.3, linestyle='--')

# 第三幅子图，列表第三列数据，花瓣长度，直方图
n3, bins3, patches3 = subplot3.hist(flower_data[:, 2], bins=20, color='red', alpha=0.7)
subplot3.set_title('花瓣长度直方图')
subplot3.set_xlabel('花瓣长度')
subplot3.set_ylabel('频数')
subplot3.grid(True, alpha=0.3, linestyle='--')

# 第四幅子图，列表第四列数据，花瓣宽度，直方图
n4, bins4, patches4 = subplot4.hist(flower_data[:, 3], bins=20, color='orange', alpha=0.7)
subplot4.set_title('花瓣宽度直方图')
subplot4.set_xlabel('花瓣宽度')
subplot4.set_ylabel('频数')
subplot4.grid(True, alpha=0.3, linestyle='--')

# 专业坐标轴样式
# ax = plt.gca()
# ax.spines['right'].set_color('none')  # 移除右边轴线
# ax.spines['top'].set_color('none')    # 移除上边轴线
# ax.spines['bottom'].set_position(('data', 0))  # 移动x轴到y=0
# ax.spines['left'].set_position(('data', 0))    # 移动y轴到x=0

# 绘制图形
plt.grid(True, alpha=0.3)

# 显示图形
plt.tight_layout()
plt.savefig('Exec-8-2-花卉数据统计.png', dpi=1000, bbox_inches='tight')
plt.show()

# 输出各个直方图向量n和各个bin区间范围
print(f'花萼长度直方图向量n：{n1}')
print(f'花萼长度直方图bin区间范围：{bins1}')
print(f'花萼宽度直方图向量n：{n2}')
print(f'花萼宽度直方图bin区间范围：{bins2}')
print(f'花瓣长度直方图向量n：{n3}')
print(f'花瓣长度直方图bin区间范围：{bins3}')
print(f'花瓣宽度直方图向量n：{n4}')
print(f'花瓣宽度直方图bin区间范围：{bins4}')