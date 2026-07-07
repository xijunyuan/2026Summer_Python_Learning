#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/06/30
# Author: Linsheng Han

import math

'''圆'''
def circle_area(r):
    return math.pi * r ** 2
def circle_perimeter(r):
    return 2 * math.pi * r

'''三角形'''
def triangle_area(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))
def triangle_perimeter(a, b, c):
    return a + b + c

'''长方形'''
def rectangle_area(a, b):
    return a * b
def rectangle_perimeter(a, b):
    return 2 * (a + b)

'''正方形'''
def square_area(a):
    return a ** 2
def square_perimeter(a):
    return 4 * a

if __name__ == '__main__':
    shape = str(input('请输入您选择的图形（圆/三角形/长方形/正方形）：'))
    method = str(input('请输入您要进行的计算（面积/周长）：'))
    match shape:
        case '圆':
            r = float(input('请输入圆的半径：'))
            if method == '面积':
                print(f'圆的面积为：{circle_area(r)}')
            elif method == '周长':
                print(f'圆的周长为：{circle_perimeter(r)}')
        case '三角形':
            a, b, c = map(float, input('请输入三角形的三边边长，用空格分开：').split( ))
            if method == '面积':
                print(f'三角形的面积为：{triangle_area(a, b, c)}')
            elif method == '周长':
                print(f'三角形的周长为：{triangle_perimeter(a, b, c)}')
        case '长方形':
            a, b = map(float, input('请输入长方形的长宽：').split( ))
            if method == '面积':
                print(f'长方形的面积为：{triangle_area(a, b)}')
            elif method == '周长':
                print(f'长方形的周长为：{triangle_perimeter(a, b)}')
        case '正方形':
            a = float(input('请输入正方形边长：'))
            if method == '面积':
                print(f'正方形的面积为：{square_area(a)}')
            elif method == '周长':
                print(f'正方形的周长为：{square_perimeter(a)}')