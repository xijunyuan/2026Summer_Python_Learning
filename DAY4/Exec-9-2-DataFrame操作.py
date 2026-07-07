#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/07/02
# Author: Linsheng Han

import pandas as pd

# 输入国家信息
country_info = {'GDP': [19.40, 30.62, 2.56, 3.37, 4.00],
                'Pop': [14.05, 3.37, 1.46, 0.68, 0.69],
                'Area': [960, 983, 1710, 55, 24]}

# 创建对象
country_df = pd.DataFrame(country_info)
country_df.columns = ['GDP', 'Pop', 'Area']
country_df.index = ['China', 'USA', 'Russia', 'France', 'UK']
print(f'已创建DataFrame对象：\n{country_df}')

# 输出元素切片
df_pcs = country_df.iloc[1:4, 1:3]
print(f'获得元素切片:\n{df_pcs}')
print(f'GDP大于10且Area大于900的行：\n{country_df.query('GDP > 10 and Area > 900')}')

# 增加数据
CPI_num = [-0.4, 2.9, 8.1, 0.9, 3.8]
country_df['CPI'] = CPI_num
print(f'修改后的DataFrame对象：\n{country_df}')

# 修改UK的Area，删除GDP列
country_df['Area'] = country_df['Area'].astype('float64')
country_df.loc['UK', 'Area'] = 24.41
country_df.drop('GDP', axis=1, inplace=True)
print(f'修改英国面积、删除GDP列之后的DataFrame:\n{country_df}')