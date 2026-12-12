age=int(input("你的年龄:"))
if age>=18:
    print("你已经成年了")
else :
    print("你还未成年")

sorce=int(input("请输入你的分数:"))
if sorce>=90:
    print("你的成绩是A")
elif sorce>=80:
    print("你的成绩是B")
else:
    print("你的成绩是C")


name=input("请输入你的姓名:")
age=int(input("请输入你的年龄:"))
if age>=18:
    print(name+"你已经成年了")
else:
    print(name+"你还未成年")
sleep=int(input("请输入你的睡眠时间:"))
if sleep>=8:
    print(name+"你睡眠时间充足") 
else:
    print(name+"你睡眠时间不足")
print(f"你的名字是{name},年龄是{age},睡眠时间是{sleep}")