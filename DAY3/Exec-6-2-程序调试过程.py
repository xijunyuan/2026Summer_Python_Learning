#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/01
# Author: Linsheng Han


def del_even(num_list):
    '''删除列表中的偶数'''
    del_list = [] #存放被删除的偶数
    original_list = num_list.copy() # 复制原始列表以避免在迭代时修改它
    for num in original_list:
        if num % 2 == 0:
            num_list.remove(num)
            del_list.append(num)

    print('被删除的偶数：', del_list)
    print('剩余的数：', num_list)

if __name__ == '__main__':
    numbers = [1, 2, 4, 5, 6, 8, 10]
    del_even(numbers)