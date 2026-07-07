#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Time: 2026/06/30
# Author: Linsheng Han


# 定义校园卡账号字典
card_dict = {}

# 输入校园卡号和账号余额
card_dict['card_number'] = int(input('请输入您的校园卡号：'))
card_dict['balance'] = float(input('请输入您的账号余额：'))


def query_balance():
    """查询账号余额"""
    print(f'您的账号余额为{card_dict["balance"]}')


def recharge(amount):
    """现金圈存"""
    if amount <= 0:
        print('圈存金额必须大于0')
        return
    card_dict['balance'] += amount
    print(f'圈存成功，当前余额为{card_dict["balance"]}')


def consume(amount):
    """刷卡消费"""
    if amount <= 0:
        print('消费金额必须大于0')
        return
    if amount > card_dict['balance']:
        print('余额不足，消费失败')
        return
    card_dict['balance'] -= amount
    print(f'消费成功，当前余额为{card_dict["balance"]}')


flag = True

while flag:
    user_cmd = input('请输入字母进行操作：'
                     '查询余额(i)，圈存及金额(r)，刷卡消费(c)，退出(q)：\n')
    match user_cmd:
        case 'i':
            query_balance()
        case 'r':
            try:
                x = float(input('输入您要圈存的金额：'))
                recharge(x)
            except ValueError:
                print('输入无效，请输入数字')
        case 'c':
            try:
                y = float(input('输入您要消费的金额：'))
                consume(y)
            except ValueError:
                print('输入无效，请输入数字')
        case 'q':
            print('感谢您的使用，再见！')
            flag = False
        case _:
            print('无效指令，请重新输入')