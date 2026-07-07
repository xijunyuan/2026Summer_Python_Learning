#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/06/30
# Author: Linsheng Han


def quadratic(a, b, c):
    '''
    求解一元二次方程 ax^2 + bx + c = 0
    三个参数 a, b, c 分别为方程的系数
    返回方程的实数解，如果无实数解则返回 None
    '''
    delta = b ** 2 - 4 * a * c
    if delta < 0:
        print("方程无实数解")
        return None
    elif delta == 0:
        x = -b / (2 * a)
        return x
    else:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)
        return x1, x2