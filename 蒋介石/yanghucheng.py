# jiangjieshi = 114514;yanghucheng =1919810
# print(jiangjieshi + yanghucheng)
# jiangjieshi2 = jiangjieshi + 1
# print(jiangjieshi2 + 1)
# num = "ok"
# print(num)
#
#
#
# base, NEW = 20.7 , 50
# print("第一个月播放量",base + NEW)
# print("第二个月播放量",base + NEW * 2)
import random
from asyncio import timeout
from functools import partial
from itertools import count
from operator import truediv
from os import name
from os.path import split
from sys import path

# 蒋介石 = "国民党头子"
# print(蒋介石)

# a = 10
# b = 20
# a,b = b,a
# print(a)
# print(b)


# a,b,c = 100,200,300
# print(a)
# print(b)
# print(c)
#
#
# print(type("hello"))
# print(type(3.1415926))
# print(type(114514))
# print(type(True))
# print(type(False))
# print(type(None))
# print(type(a))
# print(type(b))
# print(type(c))


# xian , shibian = 'AI' ,' huaicai'
# print(xian + shibian)
# print(isinstance(xian,str))
# print(isinstance(shibian,str))


# print(3 + 2)
# print('3 + 2 = 5')
# tianmen = """
# \t这是一段文字\n123456
# 这是一段文字
# 这是一段文字
# """
# print(tianmen)
# print(isinstance (tianmen,int))


# name='王洪文'
# age=32
# pro='上海国立棉花厂'
# hobby='打包国宴饭菜'
# print (f"大家好，我是{name}，今年{age}岁。来自{pro},爱好{hobby}。")

# import random
# ramdom_num = random.randint(1,100)
# while True:
#     if ramdom_num > N:
#         print("你的数字小了")
#     elif ramdom_num < N:
#         print("你的数字大了")
#     elif ramdom_num == N:
#         print("答对了,看来我们心有灵犀")
#         break
#     else:
#         print("???")
#     N =int (input("输入一个数字以比对是否与我出的相同"))
#
# print(f"无论你正确与否，揭示一下数字吧，数字是{ramdom_num}")

# num = 0
# for i in range(1,1001):
#     if i % 5 == 0:
#         num += i
# print(num)
# N = "dkjalslkjfaljkfalflajflhjfalfdalajdbbbbbbbbbbbbbbbbbbbajdlajfsFj"
# A = 0
# B = 0
# for i in N :
#     if i =="a":
#         A += 1
#     if i =="b":
#         B += 1
# int(input(f"出现字母a的次数为{A},字母b的次数为{B}"))

# # 案例一
# num = 0
# for A in range(3,51,3):
#         num += A
# print(num)
# # 案例二
# number = 0
# for B in range(7,200,7):
#     number += B
# print(number)
# # 案例三
# s = "python666,hello!"
# n = 0
# for C in s:
#     if C == "o":
#         n += 1
# print(n)
# # 案例四
# while True:
#     tank = int(input("输入一个数字，为你展现他的平方数"))
#     if tank == 0:
#         print("不要这样先生")
#         break
#     else:
#         print(f"这个数字是{tank ** 2}")
# # 案例五
# import random
# ramdom_num = random.randint(1, 50)
# count = 0
# while True:
#     emm = int(input("来猜数字吧，1-50之间，你只有5次机会"))
#     count += 1
#     if emm == ramdom_num:
#         print("运气这么好，居然猜中了")
#         break
#     elif emm < ramdom_num:
#         print(f"猜错了,小了,你已经使用了{count}次机会")
#     elif emm > ramdom_num:
#         print(f"猜错了,大了,你已经使用了{count}次机会")
#     if count >= 5:
#         print("游戏结束了")
#         break
# # 案例六
# for E in range(1,101):
#     if E % 3 == 0 and E % 5 == 0:
#         print("三五")
#     elif E % 3 == 0:
#         print("三")
#     elif E % 5 == 0:
#         print("五")
#     else:
#         print(E)
# # 案例七
# F = int(input("输入你想要的三角形金字塔高"))
# for x in range(1, F + 1):
#     for g in range(x):
#         print("*",end="")
#     print()

# homo = [1,1,4,5,1,4]
# print((type(homo)))    #type用于检验字符类型
# n =type(homo[3])
# print(n)
# print(homo[0])         #正数从第1位（0） 开始
# print(homo[-1])        #倒着数从-1开始
# homo[3] = "jiangjieshi"#更改容器内数据
# print(homo)
# del homo[0]            #del会删除容器数据
# for i in homo:
#     print(i)
# print(homo[0:5:1])

# math = [1,9,1,9,8,1,0]
# math.append(114514)                 #append用于列表最末端添加元素
# print(math)
# math.insert(0,114514)   #insert用于在列表的某一处添加元素
# print(math)
# math.remove(114514)                 #remove用于移除列表中某一个元素
# print(math)
# math.pop(0)                         #pop用于删除某一元素，未指定情况下删除最后一个（注：与del不同，pop只能删除一个元素且有可恢复删除元素）
# print(math)
# math.sort()                         #sort用于排序列表中的元素，但只有全部元素都属于同一属性才可排列
# print(math)
# math.reverse()                      #reverse用于反转列表中的元素（顾名思义）
# print(math)
#
# numlist = []

# total = 0.0
# print("i am ready")
# while True:
#     money = float(input("请输入存入的金额（填入0结束记账）："))
#     if money < 0:
#         print("非法输入，跳过")
#         continue
#     if money == 0:
#         break
#     print(f"本次你存入了{money}")
#     records.append(money)
#     total += money
# print(f"一共存了{total}元，分别是{records}")
# print("len(records) =", len(records))

# f = open("X:/新建文件夹/test.txt", "w", encoding="utf-8")
# f.write("10\n")
# f.write("20\n")
# f.write("30\n")
# f.close()
# print("写完了")

# with open("X:/新建文件夹/test.txt", "r", encoding="utf-8") as f:
#     total = 0
#     for line in f:
#         total += float(line.strip())
# print(total)

# ---------- 第一部分：输入并写入 ----------
# while True:
#     money = float(input("请输入金额（0 结束）："))
#
#     if money < 0:
#         print("非法，跳过")
#         continue
#     if money == 0:
#         break
#
#     with open("X:/新建文件夹/账本.txt", "a", encoding="utf-8") as f:
#         f.write (f"{money}\n")          # ← ① 一行写一个数，末尾要 \n
#
#
# # ---------- 第二部分：读回来统计 ----------
# count = 0
# total = 0
# with open("X:/新建文件夹/账本.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         num = float(line)               # ← ② 去掉换行、变成数字
#         total += num                   # ← ③ 笔数加一
#         count += 1                  # ← ④ 累加到总额
#
# print(f"共 {count} 笔")
# print(f"总额 {total} 元")

# count = 0
# with open("X:/新建文件夹/账本.txt", "r", encoding= "utf-8") as f:
#     for line in f:
#         num = float(line.strip())
#         if num > 10:
#             count += 1
# print(count)

# jjs = {}
# jjs["炸"] = 110000
# jjs["金"] = 4500
# jjs["套"] = jjs["金"] - 4486
# print(jjs)
# print(jjs["炸"])

# d = {"a": 1, "b": 2}
# d["c"] = d.get("c", 0) + 5
# d["a"] = d.get("a", 0) + 10
# print(d)
# print(len(d))

# s = "30,50,20"
# parts = s.split(",")
# total = 0
# for p in parts:
#     total += float(p)
# print(total, len(parts))

# count = 0
# while True:
#     a = float(input("请输入要存的金额"))
#     if a <0 :
#         print("你在逗我吗")
#         continue
#     if a == 0 :
#         break
#     else :
#         print("存款成功")
#         count += 1
# print(count)

# rows = ["吃饭,30", "交通,12", "吃饭,20"]
#
# spend = {}
#
# for r in rows:
#     parts = r.split(",")
#     name = parts[0]
#     money = float(parts[1])
#     spend[name] = spend.get(name, 0) + money
#
# print(spend)

# rows = ["吃饭,30", "交通,12", "吃饭,20"]
#
# spend = {}
#
# for r in rows:
#     parts = r.split(",")
#     name = parts[0]
#     spend[name] = spend.get(name, 0) + 1
#
# print(spend)

# total = 0
# with open("X:/新建文件夹/账本.txt", "r", encoding= "utf-8") as f:
#     for r in f:
#         money = float(r.strip())
#         total += money
# print(total)

# cishu = {}
# rows = ["吃饭,30", "交通,12", "吃饭,20"]
#
# for r in rows:                                   #在rows中寻找r
#     蒋介石 = r.split(",")                          #去掉逗号
#     name = 蒋介石[0]                               #读取名字次数
#     cishu[name] = cishu.get(name, 0) + 1  #好了我知道为什么报错了，所以这一行的代码有什么用可以仔细讲解一下吗
#
# print(cishu)

# spend = {}
# with open('X:/新建文件夹/账本.txt', 'r' ,encoding = "utf-8") as f:
#     for r in f:
#         parts = r.split(",")
#         name = parts[0]
#         money = float(parts[1])
#         spend[name] = spend.get(name, 0) + money
# for k in spend:
#     print(k, spend[k])

# def read_ledger(path):
#     spend = {}
#     with open(path, 'r' ,encoding = "utf-8") as f:
#         for r in f:
#             parts = r.split(",")
#             name = parts[0]
#             money = float(parts[1])
#             spend[name] = spend.get(name, 0) + money
#     return spend
#
#
# def show(jjs):
#     for k in jjs:
#         print(f"{k}: {jjs[k]}")
#
# try:
#     data = read_ledger("X:/新建文件夹/账本.txt")
#     show(data)
# except FileNotFoundError:
#     print("账本文件不存在，请检查路径")

# bi = 0
# qian = 0
# while True:
#     try:
#         a = float(input("来存钱吧"))
#     except ValueError:
#         print("你输入的不是数字，请重新输入")
#         continue
#     if a < 0:
#         print("跳过")
#         continue
#     if a > 0:
#         print("存钱成功，请继续")
#         bi += 1
#         qian += a
#     if a == 0:
#         break
# print(f"一共存入了{bi}笔钱，一共{qian}元")

# def bigger(a, b):
#     if a > b:
#         return a
#     return b
#
# print(bigger(3, 8))     # 应该输出 8
# print(bigger(20, 5))    # 应该输出 20

# import random
# while True:
#     secret = random.randint(1, 100)
#     count = 0
#     while True:
#         try:
#             a = int(input("来比大小吧，1-100之间大了小了我都会说"))
#         except ValueError:
#             print("请输入数字")
#             continue
#         if a < secret:
#             print("小了")
#             count += 1
#         elif a > secret:
#             print("大了")
#             count += 1
#         else:
#             count += 1
#             print(f"猜对了，你一共猜了{count}次猜中数字")
#             break
#     again = input("再玩一次？(y/n)：")
#     if again != "y":
#         break

# import requests
# print(requests.__version__)
#
# import sys
# print(sys.executable)

# import requests
#
# 蒋介石 = requests.get("https://api.github.com/repos/python/cpython")
#
# print("状态码：", 蒋介石.status_code)
# print("前 200 个字：")
# print(蒋介石.text[:200])
# data = 蒋介石.json()
#
# print("我是分割线")

# import requests
#
# r = requests.get("https://api.github.com/repos/python/cpython")
# data = r.json()
#
# print(type(data))
# print(data["full_name"])
# print(data["stargazers_count"])

# import requests
#
# repos = ["python/cpython", "torvalds/linux"]
#
# for name in repos:
#     r = requests.get(f"https://api.github.com/repos/{name}", timeout=5)
#     data = r.json()
#
# print(f"{data['full_name']} 有 {data['stargazers_count']} 个 star")

# import requests
#
# repos = ["python/cpython","torvalds/linux"]
# for name in repos:
#     r = requests.get(f"https://api.github.com/repos/{name}",timeout =3 )
#     if r.status_code != 200:
#         print("请求失败", r.status_code)
#     else:
#         data = r.json()
#         print(data["stargazers_count"])

# import requests
#
# repos = ["python/cpython", "torvalds/linux", "this-does-not-exist-xyz"]
# for name in repos:
#     r = requests.get(f"https://api.github.com/repos/{name}", timeout=3)
#     if r.status_code != 200:
#         print(f"请求失败，仓库名为:{name}。错误码为", r.status_code)
#     else:
#         data = r.json()
#         print(f"仓库名：{data['full_name']}；拥有{data['stargazers_count']} 个 star，创建于 {data['created_at']}")

# import json
#
# with open("X:/新建文件夹/账本.json", "r", encoding="utf-8") as f:
#     spend = json.load(f)
#
# print(spend)
# print(type(spend))
# print(spend["吃饭"])

# import json
# try:
#     with open(f"X:/新建文件夹/账本.json", "r", encoding="utf-8") as f:
#         spend = json.load(f)
# except FileNotFoundError:
#     spend = {}
# total = 0
#
# while True:
#     name = input("分类（回车直接结束）:")
#     if name == "" :
#         break
#     money = float(input("金额:"))
#     spend[name] = spend.get(name, 0) + money
# for k in spend:
#     total += spend[k]
# print(f"总计：{total} 元")
# with open(f"X:/新建文件夹/账本.json", "w", encoding="utf-8") as f:
#     json.dump(spend, f, ensure_ascii=False, indent=2)
# print("已保存：",spend)

