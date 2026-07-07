# !usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han
# 输入矩形的长和宽，计算周长和面积

width = float(input("请输入矩形的宽："))
length = float(input("请输入矩形的长："))

perimeter = 2 * (width + length)
area = width * length

print("矩形的周长为：%10.2f" % perimeter)
print(f"矩形的面积为：{area:10.2f}" )