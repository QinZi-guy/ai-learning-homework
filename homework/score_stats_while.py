# 《成绩统计器》while 版（选做题）
# 需求清单：
# 1. 循环让用户输入成绩，输入 -1 结束（不知道几个人，用 while）
# 2. 累加总分、统计人数
# 3. 结束后输出：共几人、总分、平均分
# 4. ⚠️ 处理特殊情况：一上来就输 -1（0 个人）——想想除以 0 的问题
# 自测：a) 输入 90/80/85/-1 → 共3人 总分255 平均85.0
#       b) 一上来就输 -1 → 不崩溃，给出友好提示
conuntdown=0
total=0
highest=0
while True:
    score=int(input("请输入成绩（输入 -1 结束）:"))
    if score==-1:
        break
    total=score+total
    conuntdown+=1
    if score>highest:
        highest=score
if conuntdown==0:
    print("没有输入任何成绩，无法计算平均分")
else:
    average=total/conuntdown
    print(f"总人数：{conuntdown}｜总分：{total}｜平均分：{average}｜最高分：{highest}")