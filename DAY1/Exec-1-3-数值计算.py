# !/usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han

import math
x = int(input("请输入第一个非零整数:"))
y = int(input("请输入第二个非零整数:"))

print(f"{x} * {y} = {x * y}")
print(f"{x} / {y} = {x / y}")
print(f"{x} // {y} = {x // y}")
print(f"{x} % {y} = {x % y}")
print(f"{x} ** {y} = {x ** y}")
print(f'{x}的{y}次幂 = {math.pow(x, y)}')
print(f'e的{x}次幂 = {math.exp(x)}')
print(f'{x}的平方根 = {math.sqrt(x)}')
print(f'{x}的正弦函数值 = {math.sin(x)}')
print(f'{x}的伽马函数值 = {math.gamma(x)}')
print(f'{x} + 0.1 = {x + 0.1}')