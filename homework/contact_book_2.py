# 《通讯录管理系统》第二阶段：查找 + 删除
# 新知识：用 return 让函数"带回东西"，再由主循环拿返回值决定打印什么
#
# 第 0 步（先做！）：打开 contact_book.py 修好第一阶段的三处问题
#   - print(f"已添加 {name}") 缩进进 add_contact 里面
#   - 删掉为了不报错加的 name = 0
#   - show_all 的循环变量改个名（for person in contacts: ...）
#   跑通自测 a/b/c，然后先 git commit 一次（提交信息写清楚改了什么），
#   再把修好的整段代码复制到下面"从下面开始"的位置，继续加功能。
#
# 第 1 步 新增 find_contact(contacts, keyword)
#   - 遍历 contacts，谁的"姓名"里包含 keyword，就 return 这个人的字典
#   - 一个都没找到 → return None（不是报错！）
#   - 自测：find_contact(contacts, "张") → 姓张那位
#           find_contact(contacts, "赵") → None
#
# 第 2 步 新增 delete_contact(contacts, keyword)
#   - 复用 find_contact：person = find_contact(contacts, keyword)
#   - 找到了 → contacts.remove(person)，return True
#   - 没找到 → return False
#   - 自测：删成功打印"已删除 XXX"，没找到打印"没有这个人"
#
# 第 3 步 菜单加两项：3. 查找联系人   4. 删除联系人
#   主循环里靠返回值决定打印什么：
#       person = find_contact(contacts, keyword)
#       if person is None:
#           print("没找到")
#       else:
#           print(f"姓名：{person['姓名']}，电话：{person['电话']}")
#
# 整机自测：
#   a) 加张三、李四 → 查"李" → 显示李四
#   b) 删"张三" → 提示已删除 → 选 2 看列表只剩李四
#   c) 删"王五"（不存在）→ 提示没有这个人，程序不崩
#   d) 查"赵" → 提示没找到，不是一堆红字
#
# 提醒三个坑：
#   - remove 删的是"列表里那个字典本身"，不是按姓名删——所以得先用 find 找到它
#   - return 之后函数立刻结束，写在 return 下面的代码永远不执行
#   - 主循环里不许直接写 person["姓名"]，person 可能是 None → TypeError
# ====== 从下面开始写你的代码 =======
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


def find_contact(contacts, keyword):
    for person in contacts:
        if keyword in person["姓名"]:
            return person
    return None


def delete_contact(contacts, keyword):
    person = find_contact(contacts, keyword)
    if person is None:
        return None
    contacts.remove(person)
    return person


contacts = []

while True:
    print("====== 通讯录 ======")
    print("1. 添加联系人")
    print("2. 查看全部联系人")
    print("3. 查找联系人")
    print("4. 删除联系人")
    print("0. 退出")
    choice = input("请选择：")
    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        show_all(contacts)
    elif choice == "3":
        keyword = input("请输入要查找的姓名关键字：")
        if keyword == "":
            print("关键字不能为空")
            continue
        person = find_contact(contacts, keyword)
        if person is None:
            print("没找到")
        else:
            print(f"姓名：{person['姓名']}，电话：{person['电话']}")
    elif choice == "4":
        keyword = input("请输入要删除的姓名关键字：")
        if keyword == "":
            print("关键字不能为空")
            continue
        person = delete_contact(contacts, keyword)
        if person is None:
            print("没有这个人")
        else:
            print(f"已删除 {person['姓名']}")
    elif choice == "0":
        break
    else:
        print("无效选择")