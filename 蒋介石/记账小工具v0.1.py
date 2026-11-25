import json
try:
    with open(f"X:/新建文件夹/账本.json", "r", encoding="utf-8") as f:
        spend = json.load(f)
except FileNotFoundError:
    spend = {}
total = 0

while True:
    name = input("分类（回车直接结束）:")
    if name == "" :
        break
    money = float(input("金额:"))
    spend[name] = spend.get(name, 0) + money
for k in spend:
    total += spend[k]
print(f"总计：{total} 元")
with open(f"X:/新建文件夹/账本.json", "w", encoding="utf-8") as f:
    json.dump(spend, f, ensure_ascii=False, indent=2)
print("已保存：",spend)