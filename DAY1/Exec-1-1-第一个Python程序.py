# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


#定义一个函数，输出变量的内容、内存地址和类型
def print_var(var_a):
    print("内容：", var_a)#输出对象的内容
    print("内存地址：", id(var_a))#输出对象的内存地址
    print("类型：%s \n" %(type(var_a)))#输出对象的类型

#创建变量
var_a = "Hello, World!"

#调用函数，输出变量信息
print_var(var_a)