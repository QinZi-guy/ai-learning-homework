# 《函数三连》—— def / 参数 / return 专项
# 本节课新知识：return（出口）、参数（入口）、变量作用域
#
# 总要求：三道题的函数里都不许 print 结果，必须 return 出去，由函数外面 print。
#   判断题：这句话之后还要拿这个值继续算吗？要 → 必须 return。
#
# 第 1 题 calc_average(scores)
#   - 算平均分，保留 2 位小数，return 出去
#   - 防御：scores 是空列表时 return 0（别让 0 做除数）
#   - 自测：calc_average([90, 80, 85]) → 85.0
#           calc_average([]) → 0
#
# 第 2 题 is_pass(score)
#   - >= 60 返回 True，否则 False
#   - 再用它统计及格人数：scores = [90, 58, 72, 45, 61]
#     循环 + if is_pass(s) → 数一数，输出 "及格 3 人，及格率 60.0%"
#   - 自测：及格 3 人（90、72、61），及格率 60.0%
#
# 第 3 题 make_card(name, age, city)
#   - 接收三个参数，return 一个字典 {"姓名": ..., "年龄": ..., "城市": ...}
#   - 注意：是 return 字典，不是 print 字典！
#   - 用法：card = make_card("张三", 21, "南宁") → print(card) → {'姓名': '张三', ...}
#   - 选做：用循环造 3 张卡放进列表，再遍历打印"姓名-城市"
#
# 提醒三个坑：
#   - 函数体必须缩进；顶格的那行属于"外面"，一启动就会执行（昨天的错题）
#   - 没有 return 的函数，返回值是 None —— 打印 None 不是报错，是"没东西"
#   - 参数个数必须对上：make_card("张三") 少一个会报 TypeError
# ====== 从下面开始写你的代码 ======
def calc_average(scores):
    if len(scores) == 0:
        return 0
    return round(sum(scores) / len(scores), 2)
scores=[]
count=int(input("要输入几个成绩:"))
for i in range(count):
    score=int(input(f"请输入第{i+1}个成绩:"))
    scores.append(score)
average=calc_average(scores)
print(f"平均分是{average}")

def is_pass(score):
    return score >= 60
scores = [90, 58, 72, 45, 61]
pass_count = 0
for s in scores:
    if is_pass(s):
        pass_count += 1
pass_rate = (pass_count / len(scores)) * 100
print(f"及格 {pass_count} 人，及格率 {pass_rate:.1f}%")


def make_card(name, age, city):
    return {"姓名": name, "年龄": age, "城市": city}
card1 = make_card("张三", 21, "南宁")
card2 = make_card("李四", 25, "北京")
print(card1) 
print(card2) 

cards = []
for i in range(3):
    name = input(f"请输入第{i+1}个人的姓名：")
    age = int(input(f"请输入第{i+1}个人的年龄："))
    city = input(f"请输入第{i+1}个人的城市：")
    card = make_card(name, age, city)
    cards.append(card)
print("姓名-城市列表：")
for card in cards:
    print(f"{card['姓名']}-{card['城市']}")
