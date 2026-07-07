#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/06/30
# Author: Linsheng Han


class People:
    '''基类 清华大学人员'''
    # 类变量 所有实例都有
    institution = 'Tsinghua University'

    def __init__(self, card_id, name, email):
        self.card_id = card_id
        self.name = name
        self.email = email
    
    # 定义类方法
    @classmethod
    def update_institution(cls, new_institution):
        cls.institution = new_institution

    # 定义类静态方法
    @staticmethod
    def  print_welcome():
        print('清华欢迎您！' \
        'Welcome to Tsinghua University!')
    
    # 实例方法
    def update_info(self, name = None, email = None):
        if name:
            self.name = name
        if email:
            self.name = email
    def query_info(self):
        print(f'【人员信息】\n所属机构：{self.institution}\n卡号：{self.card_id}\n姓名：{self.name}\n邮箱：{self.email}')

class Professor(People):
    '''教师类，继承父类People'''
    # 特有属性
    def __init__(self, card_id, name, email, title, course, salary):
        # 继承父类属性
        super().__init__(card_id, name, email)
        # 子类特有属性
        self.title = title
        self.course = course
        self.salary = salary

    # 子类特有方法
    def promote_title(self, new_title):
        self.title = new_title
        print(f'你已晋升职称为：{new_title}')
    def update_course(self, new_course):
        self.course = new_course
        print(f'你已更新所教课程为：{new_course}')
    def update_salary(self, new_salary):
        self.salary = new_salary
        print(f'你已更新薪资为：{new_salary}')

    # 重写父类方法
    def query_info(self):
        super().query_info()
        # 增加子类特有信息
        print(f'职称：{self.title}')
        print(f'所教课程：{self.course}')
        print(f'薪资：{self.salary}')
        print('-*-*-*-*-*-*-*-*-*-*-')

class Student(People):
    '''学生类，继承父类People'''
    # 特有属性
    def __init__(self, card_id, name, email, degree, major, gpa):
        # 继承父类属性
        super().__init__(card_id, name, email)
        # 学生子类特有属性
        self.degree = degree
        self.major = major
        self.gpa = gpa

    # 子类特有方法
    def change_major(self, new_major):
        self.major = new_major
        print(f'你已完成转专业，新专业为：{new_major}')
    def go_graduate(self):
        self.degree = '硕士研究生'
        print('已实现推研')
    def graduate(self):
        print(f'祝贺{self.name}同学顺利毕业！')
    def update_gpa(self, new_gpa):
        self.gpa = new_gpa
        print(f'GPA已更新，当前GPA为：{new_gpa}')
    
    # 重写父类方法
    def query_info(self):
        super().query_info()
        # 子类特有信息
        print(f'学位：{self.degree}')
        print(f'专业：{self.major}')
        print(f'平均学分绩：{self.gpa}')
        print('-*-*-*-*-*-*-*-*-*-*-')