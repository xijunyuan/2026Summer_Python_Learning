# !usr/bin/env python
# -*- coding: utf-8 -*-
# 2026/06/29
# Linsheng Han

import random

lang_tuple = ("Python", "Java", "C++")
winning_rules = {
    "Python": "Java",
    "Java": "C++",
    "C++": "Python"
}
flag = True
scores = {"玩家": 0, "电脑": 0}

while flag:
    user_input = input(
        "欢迎来到编程语言猜拳游戏！\n"
        "\n"
        "~~~~~*~~~~~*~~~~~*~~~~~*~~~~~*~~~~~\n"
        "\n"
        "请输入编程语言（Python/Java/C++），输入'quit'退出游戏："
        )
    if user_input == "quit":
        flag = False
        print(f"游戏结束！最终得分：玩家 {scores['玩家']} : 电脑 {scores['电脑']}")
        break
    elif user_input not in lang_tuple:
        print("输入错误，请重新输入！")
    else:
        computer_choice = random.choice(lang_tuple)
        print(f"电脑选择的语言是：{computer_choice}")
        print(f"玩家选择的语言是：{user_input}")
        match (user_input, computer_choice):
            case (user, comp) if winning_rules[user] == comp:
                print("玩家获胜！")
                scores["玩家"] += 1
            case (user, comp) if winning_rules[comp] == user:
                print("电脑获胜！")
                scores["电脑"] += 1
            case _:
                print("平局！")
    print(f"当前比分：{scores['玩家']} : {scores['电脑']}")