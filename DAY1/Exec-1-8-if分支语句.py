# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


month = str(input("请输入汉字月份："))
age = int(input("请输入年龄："))

months = ["一月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月"]

if age < 0 or age > 100:
    print("年龄输入错误")
elif month not in months:
    print("月份输入错误")
elif age < 6 or age > 60:
    print("该游客免票")
else:
    if month in months[3:9]:
        if age < 18:
            print("该游客半票，票价为15元")
        elif age >= 18:
            print("该游客全票，票价为30元")
    else:
        if age < 18:
            print("该游客半票，票价为20元")
        elif age >= 18:
            print("该游客全票，票价为40元")