# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han


operation_research = [101,102,103,104,105,106,107]
applied_stats = [103,104,105,108,109,110]

#1.分别创建or_set和stats_set
or_set = set(operation_research)
stats_set = set(applied_stats)

#2.找出同时选了两门课的学生学号，输出到屏幕
common_students = or_set & stats_set
print("同时选了两门课的学生学号:", common_students)

#3.找出只选了运筹学的学生学号，输出到屏幕
first_only_students = or_set - stats_set
print("只选了运筹学的学生学号:", first_only_students)

#4.找出所有不重复的学生学号输出到屏幕
print(f'所有不重复的学生学号：{or_set | stats_set}')