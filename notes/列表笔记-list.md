# 列表笔记：list（2026-12-13）

> 口诀：**列表是盒子，下标从 0 数；append 往后放，for s in 盒子挨个出。**

## 一、是什么

列表 = 一个盒子装一串东西，**收下来的数据都留着**（昨天的程序边收边忘，列表治这个）。

```python
scores = [90, 80, 85]      # 一个盒子装三个数
names = ["张三", "李四"]
```

## 二、最小代码骨架（今天的作业原型）

```python
scores = []                        # 1. 先造一个空盒子
count = int(input("要统计几个人："))
for i in range(count):
    score = int(input(f"第{i+1}个成绩："))
    scores.append(score)           # 2. 收一个，往盒子末尾放一个
print(f"全部成绩：{scores}")       # 3. 循环外！只打印一次

# 循环结束后对盒子里每个东西挨个算（手写版）
total = 0
highest = 0
for s in scores:                   # "对 scores 里的每个 s"
    total += s                     # 累加器
    if s > highest:                # 打擂台：循环内，每圈都判
        highest = s
average = round(total / len(scores), 2)   # round(x, 2) 保留 2 位小数
```

## 三、常用操作速查

| 操作 | 写法 | 例子 |
|---|---|---|
| 取值 | `scores[0]` | 下标从 **0** 开始；`[-1]` 是最后一个 |
| 追加 | `scores.append(70)` | 盒子.收东西()，不是 append(scores, 70) |
| 改 | `scores[1] = 88` | 覆盖下标 1 的值 |
| 个数 | `len(scores)` | 元素个数 |
| 成品函数 | `max()` `min()` `sum()` | 手写擂台/累加器的成品版，先会手写再用 |

## 四、错题本

| 错误 | 教训 |
|---|---|
| `socores` 当人数用（拼写+含义全错） | 人数叫 `count`/`people`，变量名见名知意 |
| "全部成绩"print 缩进在循环内，连打 3 遍 | 每圈的事在圈内，**只做一次的事放圈外** |
| `scores[3]` 报 IndexError | 3 个元素下标只有 0、1、2 |
| 拼写 `pepole` → people | p-e-o-p-l-e，错题本第 5 例 |

## 五、自测（先答再看）

1. `scores = [90, 80, 85]`，`scores[1]` 是多少？`scores[-1]` 呢？
2. 往列表末尾加一个 70，写哪句？
3. `round(68.33333, 2)` 输出什么？

答案：1. 80；85　2. `scores.append(70)`　3. 68.33
