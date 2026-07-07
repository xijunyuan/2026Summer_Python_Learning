#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han

import numpy as np

# 创建矩阵与向量
A = np.array([[1, 2, 1],
             [2, -1, 3],
             [3, 1, 2]])
b = np.array([7, 7, 18])

# 计算A行列式的值以及它的特征值和特征向量
det_A = np.linalg.det(A)
eigenvalues, eigenvectors = np.linalg.eig(A)

# 求A的逆，计算A·b
A_inv = np.linalg.inv(A)
Ab = np.dot(A, b)

# 解方程Ax = b
x = np.linalg.solve(A, b)

# 输出结果
print(f'矩阵A：\n{A}')
print(f'向量b：\n{b}')
print(f'A的行列式：{det_A}')
print(f'A的特征值：{eigenvalues}')
print(f'A的特征向量：\n{eigenvectors}')
print(f'A的逆：\n{A_inv}')
print(f'A·b：\n{Ab}')
print(f'方程Ax = b的解：\n{x}')