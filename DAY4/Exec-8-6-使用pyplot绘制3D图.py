#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import matplotlib.pyplot as plt
import numpy as np

# 中文字体配置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 绘制图形
def plot_3dsurf(X, Y, Z):
    # 生成画板，三维坐标系
    fig = plt.figure(figsize=(12, 8))
    ax = plt.axes(projection='3d')
    # 绘制曲面图，添加颜色条
    surf = ax.plot_surface(X, Y, Z, cmap='rainbow', alpha=0.8)
    cbar = fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10)
    # 定义视角，仰角30度，方位角45度
    ax.view_init(elev=30, azim=45)
    # 添加标签、标题
    ax.set_xlabel('X轴')
    ax.set_ylabel('Y轴')
    ax.set_zlabel('Z轴')
    ax.set_title('3D曲面图')
    plt.grid(True, alpha=0.3)
    plt.show()

if __name__ == '__main__':
    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)

    Z = np.sin(np.sqrt(X ** 2 + Y ** 2)) * np.exp(-0.1 * (X ** 2 + Y ** 2))
    plot_3dsurf(X, Y, Z)