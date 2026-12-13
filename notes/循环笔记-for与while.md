# 循环笔记：for 与 while（2026-12-12）

> 口诀：**for 管圈数，while 管条件；准备在圈外，判断在圈内。**

## 一、for——知道跑几圈时用

```python
total = 0                    # 准备：循环外，只做一次
highest = 0
for i in range(3):           # range(3) → 0,1,2（包头不包尾！）
    score = int(input(f"第{i+1}个成绩："))
    total += score           # 累加器：total = total + score 的简写
    if score > highest:      # 打擂台：循环内，每圈都判
        highest = score      # 挑战者更强才换人
print(total, highest)
```

- `range(5)` 是 0~4，想要 1~5 写 `range(1, 6)`
- 一段代码写一遍，重复跑 N 遍——这就是循环的全部意义

## 二、while——不知道跑几圈时用

```python
score = int(input("成绩（-1 结束）："))
while score != -1:           # 条件成立就一直跑
    total += score
    count += 1
    score = int(input("成绩（-1 结束）："))   # ← 更新！漏了就死循环
```

- 四件套：初始化 → while 条件 → 循环体 → **更新**
- 死循环保命键：**Ctrl + C**
- `while True:` + `break`：靠 break 停（猜数字用的就是它）
- 用户可能一个数都不输时，除法前加 `if count > 0:` 防崩溃

## 三、怎么选

圈数是数字给的 → **for**；由用户行为决定 → **while**。

## 四、错题本

| 错误 | 教训 |
|---|---|
| `highest=0` 缩进进循环，每圈清零 | 初始化放循环**外** |
| `if` 顶格在循环外，只比最后一次 | 判断放循环**内** |
| 一行塞三个嵌套三元，逻辑写反 | 一行只做一件事 |
| 拼错 `conuntdown` | 命名要对，Ctrl+F2 全局改名 |

## 五、自测（先答再看）

1. `range(3)` 生成哪几个数？
2. `total += score` 等价于哪句？
3. while 缺哪一行会死循环？怎么救？

答案：1. 0、1、2　2. `total = total + score`　3. 缺"更新"行；Ctrl + C
