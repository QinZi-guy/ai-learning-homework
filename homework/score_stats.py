# 《成绩统计器》
# 需求清单（写完每项在行尾打个 x 自查）：
# 1. 问用户要统计几个人（int）
# 2. 用 for 循环逐个问成绩（int），累加总分
# 3. 用 if 找最高分（准备 highest = 0，每圈比较更新）
# 4. 循环结束后输出：总人数、总分、平均分、最高分
# 自测标准：3 人，成绩 90/80/85 → 总分 255、平均 85.0、最高 90
# 选做：用 while 写"输入 -1 结束"的版本
total=0
highest=0
people=int(input("请输入要统计的人数:"))
for i in range(people):
    score=int(input(f"请输入第{i+1}个人的成绩:"))
    total=score+total
    if score>highest:
        highest=score
average=total/people
print(f"总人数：{people}｜总分：{total}｜平均分：{average}｜最高分：{highest}")