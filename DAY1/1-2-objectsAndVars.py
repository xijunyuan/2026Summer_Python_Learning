# !usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


list_a = [1, 2, 3, 4, 5]
list_b = list_a
list_c = [1, 2, 3, 4, 5]

print("list_a的内存地址：", id(list_a))
print("list_b的内存地址：", id(list_b))
print("list_c的内存地址：", id(list_c))

print(list_a is list_b)  # True
print(list_a is list_c)  # False
print(list_a == list_c)  # True
print(list_b is list_a)  # True

'''
大驼峰命名法（Pascal Case）：每个单词的首字母大写，单词之间没有分隔符。例如：MyClassName、StudentInfo。
小驼峰命名法（Camel Case）：第一个单词的首字母小写，后续单词的首字母大写，单词之间没有分隔符。例如：myVariableName、studentInfo。
一般而言，大驼峰用于类名，而小驼峰用于变量名和函数名。
使用下划线命名法（Snake Case）：单词之间使用下划线分隔，所有字母小写。例如：my_variable_name、student_info。
下划线命名法常用于函数名和变量名，尤其是在Python中，遵循PEP 8风格指南。
'''