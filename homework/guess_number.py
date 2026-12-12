# 《猜数字游戏》—— while 循环练习
# 需求清单：
# 1. 程序里藏一个答案：secret = 42（写死，别用 input 问答案！）
# 2. 准备一个计数器 count = 0
# 3. while True 循环：
#    - 问用户猜的数字（int），每猜一次 count 加 1
#    - 猜对（== secret）→ 输出"恭喜猜对！共猜了 X 次" → break
#    - 猜大了（> secret）→ 提示"大了，再猜"
#    - 猜小了（< secret）→ 提示"小了，再猜"
# 自测：
#   a) 一上来就猜 42 → "恭喜猜对！共猜了 1 次"
#   b) 先猜 100 → "大了"；再猜 20 → "小了"；再猜 42 → "恭喜...共猜了 3 次"
count=0
secret=42
while True:
    guess=int(input("请输入你要猜的数字："))
    count+=1
    if guess==secret:
        print(f"恭喜你猜对了！共猜了 {count} 次")
        break
    elif guess>secret:
        print("大了，再猜")
    else:
        print("小了，再猜")