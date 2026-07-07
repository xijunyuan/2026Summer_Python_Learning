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


if __name__ == '__main__':

    # 1.测试类方法和静态方法
    People.print_welcome()
    print(f'当前所属机构：{People.institution}')
    print('是否需要更换所属机构？[Y/N]')
    if str(input()) == 'Y':
        new_institution = str(input('请输入您新的所属机构：\n'))
        People.update_institution(new_institution)
    else:
        People.print_welcome()

    # 2.创建教师对象
    prof = Professor('P202606001', '张三', 'sanzh@tsinghua.edu.cn','长聘副教授','运筹学','10000元/月')

    # 3.创建学生对象
    stu = Student('S202606001','里斯','sili@mails.tsinghua.edu.cn','本科生','元培学院','3.6')

    # 4.展示各自查询方法，体现多态
    print('-----查询当前教师信息-----')
    prof.query_info()
    print('-----查询当前学生信息-----')
    stu.query_info()

    # 5.调用子类特有方法
    print("--- 调用教师特有方法 ---")
    prof.promote_title("教授")
    prof.update_course("算法设计与分析")
    prof.update_salary(18000)

    print("\n--- 调用学生特有方法 ---")
    stu.change_major("人工智能")
    stu.update_gpa(3.9)
    stu.go_graduate()
    stu.graduate()

    # 6.调用继承自父类的通用方法（更新个人信息）
    print("\n--- 更新学生邮箱（继承自父类的方法）---")
    stu.update_info(email="linew@tsinghua.edu.cn")
    stu.query_info()   # 再次查询，邮箱已变，且仍包含学生特有信息（多态）