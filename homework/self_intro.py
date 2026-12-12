name=input("请输入你的姓名:")
age=int(input("请输入你的年龄:"))
if age>=18:
    print(f"{name}，你已经成年了")
else:
    print(f"{name}，你还未成年")
sleep=int(input("请输入你的睡眠时间:"))
if sleep>=8:
    print(f"{name}，你睡眠时间充足") 
else:
    print(f"{name}，你睡眠时间不足")
print(f"名字：{name}｜年龄：{age}｜睡眠：{sleep}小时")
