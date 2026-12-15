# 函数笔记：def（2026-12-14 ~ 12-15）

> 口诀：**def 只登记，括号才开工；参数进门口，return 出来；房间里的变量，出门就忘，盒子里的东西改了外面看得见。**

## 一、是什么

函数 = **给一段代码起个名字**。写完 `def` 那一刻程序没反应，是正常的：它只是把代码装进袋子、起了名字，还没喊。

喊它才动：`函数名()`。**不写括号 = 只把袋子拿给你看，它不动。**

## 二、最小骨架（第二阶段作业原型）

```python
def find_contact(contacts, keyword):     # 定义：要两样材料——本子、要找的字
    for person in contacts:              # 一页页翻
        if keyword in person["姓名"]:    # in = "包含"，不是 "=="
            return person                # 找到就交出去，函数立刻结束
    return None                          # 翻完了还没有 → 交回一个"空"

person = find_contact(contacts, "张")    # 调用：拿回来的可能是字典，也可能是 None
if person is None:
    print("没找到")
else:
    print(f"姓名：{person['姓名']}，电话：{person['电话']}")
```

## 三、速查表

| 事 | 写法 | 要点 |
|---|---|---|
| 定义 | `def 名(参数):` | 定义了 ≠ 执行 |
| 调用 | `名(真货)` | 漏括号打印出来是 `<function ...>` |
| 参数 | `def f(a, b)` | 少一个多一个都报 TypeError |
| 返回 | `return 值` | 一执行就结束函数，后面的代码是死代码 |
| 没写 return | 返回 `None` | 打印 None 不是报错，是"没东西" |
| 早退（守卫式） | `if xxx is None: return None` | 把坏情况挡门口，后面少缩进一层 |
| 作用域 | 函数内赋值 | 房间里新建的变量，出门就没了 |
| 可变对象 | `lst.append(x)` | 改盒子内容，外面看得见；`lst = []` 换盒子，外面看不见 |

**参数三种写法**：位置（按顺序对号入座，**顺序错了不报错，最危险**）、关键字（`f(city="南宁", name="张三")`，看名字不看顺序）、默认值（`def f(a, b=10)`，带默认值的必须放最后）。

## 四、print 和 return 的分工

| | print | return |
|---|---|---|
| 给谁 | 给人看 | 给程序用 |
| 外面接得住吗 | 接不住，`x = f()` 得到 None | 接得住 |
| 什么时候用 | 最后一层显示 | 中间层计算 |

判断标准一句话：**这句话之后还要拿它继续算吗？要 → return。**

返回什么，调用方就只能拿到什么：返回 `True` 只知道"成功了"，返回 `person` 才能打印"已删除 张三"。

## 五、错题本（这三天真踩的）

| 错误 | 教训 |
|---|---|
| `print(f"已添加 {name}")` 顶格写在 def 外面 | 一启动就打印"已添加 0" → 属于函数的话必须缩进进函数 |
| 为了不报错加 `name = 0` | 创可贴：根因是 print 站错了房间 |
| 新函数写在 `while True` **后面** | 程序进了循环就出不来，走不到那几行 → 函数等于不存在，调用就 `NameError`。**先造工具，最后开工** |
| 删完只打印"已删除 张" | `return True` 信息量太少 → `return person` |
| 关键字直接回车 | `"" in "张三"` 是 True，会删掉第一个人 → `if keyword == "": continue` |

## 六、通讯录第二阶段：谁干什么

```
add_contact(contacts)           问姓名电话 → 造字典 → append → 打印"已添加 XXX"
show_all(contacts)              空就报空，否则逐个打印
find_contact(contacts, keyword) 翻本子 → 姓名里含关键词 → return 那个人；否则 return None
delete_contact(contacts, keyword) 先 find → None 就 return None → 否则 remove → return 那个人
```

分工规矩：**函数只管算，打印交给调用方；主循环放在文件最后。**

主循环里拿返回值的固定套路：

```python
person = find_contact(contacts, keyword)
if person is None:          # 先判空，再取值，顺序不能反
    print("没找到")
else:
    print(f"姓名：{person['姓名']}，电话：{person['电话']}")
```

## 七、小词条

- `in`：判断"里面有没有"。`"张" in "张三"` → True；`"王" in "张三"` → False
- `None`：空的、没有。`is None` / `is not None` 是固定搭配（不写 `== None`）
- `continue`：这一圈到此为止，回循环开头；`break` 是整个循环结束
- `remove(person)`：按人删，不按名字删——所以得先 `find` 到那个人

## 八、自测（先答再看）

1. 写了 `def` 但没调用，函数里的代码会执行吗？
2. `def g(): pass`，`x = g()` 之后 x 是什么？
3. 函数里 `lst.append(1)` 和 `lst = [1]`，哪个外面看得见？
4. 为什么 `return None` 必须写在 `for` 循环**外面**？
5. 删完想打印"已删除 张三"，`delete_contact` 该返回什么？
6. `'NoneType' object is not subscriptable` 一般说明什么？

答案：1. 不会　2. `None`　3. `append` 看得见，重新赋值看不见
4. 写在里面，第一个不匹配的人出现就返回 None，后面的人永远查不到
5. 返回被删的那个字典，不是 True　6. 拿到的是 None 却当字典用了——"没找到"没判断

## 附：三个 5 行小实验（随时可跑）

```python
# 1. 不喊不动
def hello():
    print("我干活了")
print("程序走到这里了")        # 只看到这句

# 2. 喊一声 vs 拿回来
def calc():
    print(85)
def calc2():
    return 85
print(calc(), calc2())         # None 85

# 3. 房间
name = 0
def change():
    name = "张三"
change()
print(name)                    # 0
```