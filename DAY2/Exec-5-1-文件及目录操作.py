#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/06/30
# Author: Linsheng Han


import os
import re
import shutil

# ==================== （1）新建目录和文件 ====================
# 在当前目录下新建目录 "data"
if not os.path.exists("data"):
    os.mkdir("data")
    print("已创建目录：./data")

my_student_id = "2025012949"
csv_filename = f"{my_student_id}.csv"
file_path = os.path.join("data", csv_filename)
print(f"目标文件：{file_path}")


# ==================== （2） ====================
def validate_student_record(line):
    """
    校验一行录入数据，返回 (是否合法, 错误信息, 解析后的列表)
    """
    parts = line.strip().split('，')  # 题目要求以中文逗号隔开
    if len(parts) != 4:
        return False, "格式错误：请用中文逗号（，）隔开学号、姓名、性别、成绩", None

    sid, name, gender, score_str = parts

    # 1. 校验学号：10位数字
    if not re.fullmatch(r'\d{10}', sid):
        return False, "学号错误：必须为10位数字", None

    # 2. 校验姓名：不能为空（去除空格后）
    if len(name.strip()) == 0:
        return False, "姓名错误：不能为空", None

    # 3. 校验性别：不能为空（去除空格后）
    if len(gender.strip()) == 0:
        return False, "性别错误：不能为空", None

    # 4. 校验成绩：0-100 的整数
    try:
        score = int(score_str)
        if not (0 <= score <= 100):
            return False, "成绩错误：必须在0~100之间", None
    except ValueError:
        return False, "成绩错误：必须为整数", None

    return True, "校验通过", [sid, name.strip(), gender.strip(), score]


print("\n=== 开始录入5位学生成绩 ===")
print("格式要求：学号(10位数字)，姓名(汉字)，性别(汉字)，成绩(0-100的整数)")
print("请用中文逗号（，）隔开，例如：2024000001，张三，男，95")

records = []  # 存储合法记录
count = 0

while count < 5:
    user_input = input(f"请输入第 {count+1} 位学生信息：")
    ok, msg, data = validate_student_record(user_input)
    if not ok:
        print(f"录入有误：{msg}，请重新输入")
        continue
    records.append(data)
    count += 1
    print(f"✓ 第 {count} 位学生录入成功")

# 写入 CSV 文件
with open(file_path, 'w', encoding='utf-8-sig') as f:
    # 写入表头
    f.write("学号,姓名,性别,成绩\n")
    for record in records:
        f.write(f"{record[0]},{record[1]},{record[2]},{record[3]}\n")

print(f"所有成绩已保存至：{file_path}")


# ==================== （3）备份成绩单 ====================
# 备份到当前目录的父目录（使用相对路径 ".."）
parent_dir = ".."
backup_filename = f"{my_student_id}.csv.backup"
backup_path = os.path.join(parent_dir, backup_filename)

# 使用 shutil.copy2 保留元数据，或用 shutil.copy
shutil.copy2(file_path, backup_path)
print(f"备份成功：{backup_path}")


# ==================== （4）读取备份成绩单并显示 ====================
print("\n=== 读取备份文件内容 ===")
with open(backup_path, 'r', encoding='utf-8-sig') as f:
    for line in f:
        print(line.strip())   # strip 去掉末尾换行，保留内容

print("=== 读取完成 ===")