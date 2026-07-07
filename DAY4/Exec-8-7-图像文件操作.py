#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import matplotlib.pyplot as plt
import numpy as np

# 中文字体配置（可选，不影响图像显示）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 读取图像文件，获取RGB三维数组
img = plt.imread('data/panda.jpg')  # 请确保路径正确

# 显示原始图像
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title('原始图像 (RGB)')
plt.axis('off')   # 去掉坐标轴

# 2. 将绿色和蓝色通道设置为0
img_modified = img.copy()      # 创建副本以免修改原数据
img_modified[:, :, 1] = 0      # 绿色通道置0
img_modified[:, :, 2] = 0      # 蓝色通道置0

# 显示修改后的图像
plt.subplot(1, 2, 2)
plt.imshow(img_modified)
plt.title('仅保留红色通道 (G=0, B=0)')
plt.axis('off')

plt.tight_layout()
plt.show()

# 3. 使用imsave保存修改后的数组为图像文件
plt.imsave('DAY4\panda_red_only.jpg', img_modified)   # 保存为JPEG格式（会自动处理）
print("修改后的图像已保存为 'panda_red_only.jpg'")