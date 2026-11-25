# name = input("输入你的名字:")
# age = input("输入你的年龄:")
#
#
# print(f"你的名字是{name} , 年龄为:{age}")
from functools import total_ordering
from traceback import print_tb
from unittest import case

# total = 10000.1
# password = input("输入你的密码")
# print(f"密码正确.{password}")
# print(f"您的余额为{total}")
# num = input("请输入你的取款金额:")
# print(f"取款后金额为{total - int(num)}")

# num = input("加减法计算工具：请输入一个数字")
# num2 = input("在输入一个")
# print(f"加法结果为{float(num) + float(num2)},减法结果为{float(num) - float(num2)}")

# num1 = input("来比大小吧，输入一个数字")
# num2 = input("你知道规矩，再来一个")
# print(f"结果：{num1<=num2}")

# num = 114514
# print(num <= 100)

# num = input('输入一个整数:')
# n = int(num)
# print(f"{n}不在10-20之间吗", n< 10 or n> 20)

# print("请选择你的结局")
# num = input("请输入兵力数字：")
# bingli =int(num)
# if bingli > 60:
#     print("优势在我")
# if bingli <= 60:
#     print("睡衣登山大赛的来")

# Raccount = "8888"
# Rpassword = "daoqiangpao"
#
# Account = input("请输入你的账户名：")
# password =input("请输入你的账户密码：")
# if Account == Raccount and password == Rpassword:
#     print("登陆成功，即将进入Acfan")
# else:
#     print("账户名或密码错误，请重试")

# Answer =int(input("请输入一个年份数字以判断"))
# if (Answer % 100 != 0 and Answer % 4 == 0) or Answer % 400 == 0:
#     print("是闰年")
# else:
#     print("不是，一边去")

# Number = int(input("输入一个数字"))
# if Number % 2 == 0:
#     print("偶数来袭")
# else:
#     print("奇数来袭")

# age = int(input("您是否已满18周岁？输入您的年龄："))
# if age >= 18:
#     print("欢迎进入")
# else:
#     print("一边去")

# number = float(input("判断正负"))
# if number <0:
#     print("负数")
# elif number > 0:
#     print("正数")
# else:
#     print("滚木")

# MateNum = int(input("你的成绩及格了吗？"))
# if MateNum >= 60:
#     print("恭喜啊没挂科")
# else:
#     print("切，不过如此")

# Account = "admin"
# Password = "admin"
# A = input("请输入账号")
# B = input("请输入密码")
# if A == "admin" and B == "admin":
#     print("welcome to Acfan")
# else:
#     print("emm")

# Class = float(input("请输入你的成绩以获取等级"))
# if Class >= 85:
#     print("A级，恭喜上岸")
# elif Class >= 60 and Class <85:
#     print("B级，运气这么好")
# else:
#     print("下次再来")

# money = float(input("根据购买金额以获得折扣以及最终价格："))
# if money <= 100:
#     print(f"无折扣，实际价格为{money}")
# elif money > 100 and money <= 300:
#     print(f"物品总价为{money}触发95折！实际付款价格为：{money * 0.95}")
# elif money > 300 and money <= 500:
#     print(f"物品总价为{money}触发9折！实际付款价格为：{money * 0.9}")
# else:
#     print(f"物品总价为{money}触发8折！实际付款价格为：{money * 0.8}")

# a = int(input("请输入第一个边长"))
# b = int(input("请输入第二个边长"))
# c = int(input("请输入第三个边长"))
# if a + b > c and b + c > a and c + a > b:
#     if a==b and b==c:
#         print("等边三角形")
#     elif a==b or b==c or a==c:
#         print("等腰三角形")
#     else:
#         print("只是一个普普通通的三角形")
# else:
#     print(f"{a}，{b}，{c}三边之长不能组成三角形")

# water = float(input("北京市实行阶梯电费，请输入您本月所用电费："))
# if water < 2880:
#     print(f"您的所用电在2880度以下，电费单价为0.4883元，您本月电费为{water * 0.4883}")
# elif water >= 2880 and water <= 4800:
#     print(f"您本月所用电区间在2880-4800度之间，在此区间电费单价为0.5383元。您本月电费为；{2880 * 0.4883 +(water - 2880) * 0.5383}")
# else:
#     print(f"你这家伙用电用的很开心嘛，4800度以上的电费单价为0.7883。您本月电费为{2880 * 0.4883 +(4800 - 2880) * 0.5383
#      + (water - 4800) * 0.7883}")

# day = int(input(f"每天都要干些什么，今天是周"))
# match day:
#     case 1:
#         print("上学")
#     case 2:
#         print("上班")
#     case 3:
#         print("实习")
#     case 4:
#         print("玩游戏")
#     case 5:
#         print("休息")
#     case 6 | 7:
#         print("发呆")
#     case _:
#         print("你在逗我吗")

# num1 = float(input("请输入第一个数字"))
# num2 = float(input("请输入第二个数字"))
# oper = input("请输入+ - * /运算符以输入")
# match oper:
#     case "+":
#         print(num1 + num2)
#     case "-":
#         print(num1 - num2)
#     case "*":
#         print(num1 * num2)
#     case "/" if num2 == 0:
#         print("0不能做除数")
#     case "/":
#         print(num1 / num2)
#     case _:
#          print("请不要点炒饭谢谢")

# play = input("来玩游戏吧")
# match play:
#     case "w"|"W"|"straight":
#         print("向前走")
#     case "s"|"S"|"back":
#         print("向后走")
#     case "a"|"A"|"left":
#         print("向左走")
#     case "d"|"D"|"right":
#         print("向右走")
#     case "space":
#         print("跳跃")
#     case "j"|"J":
#         print("攻击")
#     case"esc"|"ESC":
#         print("退出游戏")
#     case _:
#         print("输入无效")

# i = 0
# while i < 10:
#     print("人生路漫漫")
#     i = i + 1
# else:
#     print("感谢观看")

# total = 0
# i = 1
# while 1 <= i <= 100:
#     if i % 2 == 0:
#         total += i
#     i += 1
# print(f"1-100累加之和为{total}")

# msg = input("输入你想要的变量名")
# for i in msg:
#     print(i)
# else:
#     print("循环结束")

# total = 0
# for i in range(1, 101,2):
#         total += i
# print(f"0-100奇数之和为{total}")

# total = 0
# for i in range(102,501,3):
#         total += i
# print(f"100-500之间3的倍数之和为{total}")

# m = int(input("输入长方形的长度"))
# n = int(input("输入长方形的宽度"))
# for i in range(n):
#     for i in range(m):
#         print("*",end="  ")
#     print()

# m = int(input("请输入X轴的值"))
# n = int(input("请输入Y轴的值"))
# for i in range(m):
#     for I in range(n):
#         print("#",end="  ")
#     print()
#
# L = int(input("请输入直角三角形的长度"))
# for A in range(1,L+1):
#         for B in range(A):
#             print("*",end="  ")
#         print()
#
# P = int(input("请输入直角三角形的长度"))
# for o in range(P,0,-1):
#         for S in range(o):
#             print("*",end="  ")
#         print()

# for i in range(1,10):
#         for I in range(1,i+1):
#             print(f"{i}*{I} = {i*I:<4}", end="  ")
#         print()
# for i in range(9,0,-1):
#         for I in range(1,i+1):
#             print(f"{i}*{I} = {i*I:<4}", end="  ")
#         print()

# num = int(input("请输入你所呈现的数字金字塔层数量"))
# for i in range(1,num+1):
#     for n in range(1,i+1):
#         print("*",end=" ")
#     print()

# m = int(input("输入长方形的长度"))
# n = int(input("输入长方形的宽度"))
# for I in range(n):
#     for i in range(m):
#         if (i + I) % 2 == 0:
#             print("*", end="")
#         else:
#             print("+", end="")
#     print()

# while True:
#     N = input("请输入您的账户名:")
#     P = input("请输入您的账户密码:")
#     if N == "" or P == "":
#         print("输入的账户名与密码为空")
#     elif N =="admin" and P == "114514":
#         print(f"欢迎回来，{N}。即将进入主页")
#         break
#     elif N =="zhangsan" and P == "1919810":
#         print(f"欢迎回来，{N}。即将进入主页")
#         break
#     elif N =="xiaoping" and P == "tank":
#         print(f"欢迎回来，{N}。即将进入主页")
#         break
#     else:
#         print("账户名或密码错误，或遇到了未可知的错误")

# 陈璧君 = {}
# with open('X:/新建文件夹/账本.txt', 'r' ,encoding = "utf-8") as 孙中山:
#     for q in 孙中山:
#         汪精卫 = q.split(",")
#         干了什么 = 汪精卫[0]
#         花费 = float(汪精卫[1])
#         陈璧君[干了什么] = 陈璧君.get(干了什么, 0) + 花费
# for 蒋介石 in 陈璧君:
#     print(蒋介石,陈璧君[蒋介石])

# def wjw(名字):
#     print(f"你好{名字}" * 20)
#
# wjw("小明")

# def sum_file(path):
#     total = 0
#     with open(path, 'r' ,encoding = "utf-8") as f:
#         for line in f:
#             total += float(line)
#     return total
# print(sum_file("X:/新建文件夹/kskbl.txt"))

def kskbl(a , b):
    return a * b

print(kskbl(2,3))