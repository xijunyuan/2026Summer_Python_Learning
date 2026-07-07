# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


tuple_China = '中国', 14.12, '北京', ['上海', '广州', '深圳']

tuple_China[3].append('杭州')  # 在元组tuple_China的第四个元素中添加'杭州'
print('人口（亿）:', tuple_China[1])  # 输出元组tuple_China的第二个元素
print('主要城市:', tuple_China[-1])  # 输出元组tuple_China的第四个元素

list_China = list(tuple_China)  # 将元组tuple_China转换为列表list_China
tuple_China = tuple(list_China)  # 将列表list_China转换为元组tuple_China2
print(list_China,type(list_China))
print(tuple_China,type(tuple_China))

country, population, capital, major_cities = tuple_China  # 将元组tuple_China的元素分别赋值给变量country、population、capital和major_cities
print(country, population, capital, major_cities)  # 输出变量country、population、capital和major_cities的值