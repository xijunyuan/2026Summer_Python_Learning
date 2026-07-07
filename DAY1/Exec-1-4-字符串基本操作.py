# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han

id_number = int(input("请输入您的身份证号码："))
print(f'1.您的身份证号码长度为：{len(str(id_number))}位')#输出字符串长度
id_17 = str(id_number)[:17]
print(f'2.判断输出前十七位是否是数字：{id_17.isdigit()}')#判断前十七位是否为数字
print(f'3.前六位地址码内容为：{id_17[:6]}')#输出前六位内容
print(f'4.第七到十四位出生日期为：{id_17[6:14]}')#输出第七到十四位内容
print(f'5.性别码为：{str(id_number)[-2]}')#输出性别码
print(f'6.输出校验码：{str(id_number)[-1]}，判断输出是否为字母：{str(id_number)[-1].isalpha()}')#输出校验码