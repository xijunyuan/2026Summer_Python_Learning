#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import pandas as pd

# 读取csv文件并保存为xlsx文件
CPI_datas = pd.read_csv('data\CPI_202505-202605.csv', delimiter=',',  index_col=[0])
CPI_datas.to_excel('DAY4\CPI_202505-202605.xlsx')

# 读取xlsx文件并保存为DataFrame对象
CPI_df = pd.read_excel('DAY4\CPI_202505-202605.xlsx', index_col=[0])
print(f'得到的DataFrame对象:\n{CPI_df}')