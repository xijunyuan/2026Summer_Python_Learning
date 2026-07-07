# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


list_GDP = [['Year','China'],
            [2022,17.88,25.74,2.27],
            [2022,17.79,27.36,2.02]
            ]
GDP_2025 = [2025,19.40,30.62,2.56]
GDP_2024 = [2024,18.94,29.20,2.16]

#1.在列表list_GDP的第一个元素之后插入['USA','France']
list_GDP.insert(1, ['USA', 'France'])
#2.把列表GDP_2025插入到列表list_GDP的尾部
list_GDP.append(GDP_2025)
#3.把列表list_GDP中的“france”替换为"Russia"
list_GDP[1][1] = 'Russia'
#4.把列表GDP_2024插入到列表list_GDP的最后一个元素之前
list_GDP.insert(-1, GDP_2024)
#5.取出列表list_GDP最后一个元素中除第一个元素之外的所有元素，放到列表x中，x中元素按大小排序，输出最大值
x = list_GDP[-1][1:]
x.sort()
print(x[-1])