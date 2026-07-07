#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han

def quadratic(a, b, c):
    '''解方程 ax^2 + bx + c = 0，如果无解或出错则抛出异常'''
    if a == 0:
        raise ValueError('a 不能为 0，这不是一元二次方程')
    
    delta = b ** 2 - 4 * a * c
    
    if delta < 0:
        raise ValueError('方程无实数解')
    elif delta == 0:
        return -b / (2 * a)
    else:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)
        return x1, x2

if __name__ == '__main__':
    try:
        # 把所有可能出错的交互都放在这个 try 里
        a = int(input('请输入a的值：'))
        b = int(input('请输入b的值：'))
        c = int(input('请输入c的值：'))
        
        result = quadratic(a, b, c)
        print(f'方程的解为：{result}')
        
    except ValueError as e:
        # 这里会同时捕获：输入非数字、a=0、delta<0 的所有 ValueError
        print(f'输入或计算错误：{e}')
    except ZeroDivisionError:
        # 虽然已经判断 a=0，但保留这个以防万一
        print('程序内部除零错误，请检查参数')