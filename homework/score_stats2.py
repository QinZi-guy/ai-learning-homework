# 《成绩统计器 2.0》任务清单
# 本节课新知识：列表 list、append、len、max、round
#
# 要求：
# 1. 问要统计几个人（int）
# 2. for 循环收成绩，用 append 存进列表
# 3. 循环结束后，手写累加和打擂台求总分、最高分
#    （用 for s in scores: 遍历，不许用 sum/max）
# 4. 输出四行：全部成绩、总分、平均分（用 round(x, 2)）、最高分
# 5. 最后再用内置函数对照输出一次 max(scores)，验证和手写版一致
# 6. 选做：统计及格率（>=60 分的人数占比）
#
# 自测标准：3 人，90/80/85
#   → 全部成绩：[90, 80, 85]
#   → 总分 255、平均 85.0、最高 90
#   → 手写版和 max() 结果一致
#
# 提醒三个坑：
#   - scores[3] 会报 IndexError：下标从 0 开始，三个元素只有 0、1、2
#   - highest = 0 写在循环外（上次的错题！）
#   - append 的写法是 scores.append(score)，不是 append(scores, score)
# ====== 从下面开始写你的代码 ======
scores = []
pepole = int(input("请输入要统计的人数:"))
for i in range(pepole):
    score = int(input(f"请输入第{i+1}个人的成绩:"))
    scores.append(score)
print(f"全部成绩：{scores}")
total = 0
highest = 0
for s in scores:
    total = s+total
    if s > highest:
        highest = s
average = round(total / len(scores), 2)
print(f"总分：{total}｜平均分：{average}｜最高分：{highest}")
print(f"内置函数 max() 结果：{max(scores)}")