# 《通讯录管理系统》任务清单（第一阶段：骨架 + 添加 + 查看）
# 新知识：def 函数、参数、调用
#
# 运行效果目标：
#   ====== 通讯录 ======
#   1. 添加联系人
#   2. 查看全部联系人
#   0. 退出
#   请选择：
#
# 要求：
# 1. 定义函数 add_contact(contacts)：
#    - 问姓名、电话
#    - 造字典 {"姓名": name, "电话": phone}，append 进 contacts
#    - 打印"已添加 XXX"
# 2. 定义函数 show_all(contacts)：
#    - 遍历 contacts，逐行打印每个人的信息
#    - 如果列表是空的，打印"通讯录是空的"（if len(contacts) == 0）
# 3. 主循环（写在最后，不在任何函数里）：
#    - contacts = [] 先造空列表
#    - while True: 打印菜单 → 问选择
#    - 选择 "1" → 调用 add_contact(contacts)
#    - 选择 "2" → 调用 show_all(contacts)
#    - 选择 "0" → break 退出
#    - 其他 → 打印"无效选择"
#
# 自测标准：
#   a) 连续添加 2 个人 → 选 2 能看到两个人
#   b) 不添加任何人直接选 2 → 显示"通讯录是空的"
#   c) 选 0 → 程序正常结束
#
# 提醒三个坑：
#   - def 只是装盒，必须写 函数名() 才会执行
#   - 调用时要传参：add_contact(contacts)，括号里不能空着
#   - 菜单循环里判断的是字符串 "1"，input 不用 int() 转换
# ====== 从下面开始写你的代码 ======
def add_contact(contacts):
    name = input("请输入姓名：")
    phone = input("请输入电话：")
    contact = {"姓名": name, "电话": phone}
    contacts.append(contact)
    print(f"已添加 {name}")
def show_all(contacts):
    if len(contacts) == 0:
        print("通讯录是空的")
    else:
        for person in contacts:
            print(f"姓名：{person['姓名']}，电话：{person['电话']}")
contacts = []
while True:
    print("====== 通讯录 ======")
    print("1. 添加联系人")
    print("2. 查看全部联系人")
    print("0. 退出")
    choice = input("请选择：")
    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        show_all(contacts)
    elif choice == "0":
        break
    else:
        print("无效选择")

