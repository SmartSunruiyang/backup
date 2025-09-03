# Create by ruiyang in 2022/5/10 ~ Version: Python 3.9
from tkinter import *
from tkinter import messagebox
import logging
import json

# 日志
logging.basicConfig(level=logging.INFO, format=' %(asctime)s - %(levelname)s - %(message)s')


# 登陆的类
class Login:
    # 用户的信息
    __user_info = {'Admin': '123456', 'stu': '123456'}

    def __init__(self):
        # 窗口基础设置，容器
        self.root = Tk()
        self.root.geometry("720x480")
        self.root.title("学生信息管理系统")
        # 变量的初始化
        self.search = Search(self)
        self.input = InputFrame(self)
        self.delete = DeleteFrame(self)
        self.change = ChangeFrame(self)
        self.find = Find(self)
        self.login_info = None
        self.user_name = None
        self.user_name_entry = None
        self.user_password = None
        self.user_password_entry = None
        self.login_button = None
        self.login_info_2 = None
        self.ua = True
        self.login()

    # 用户登录界面
    def login(self):
        self.destroy_all()
        # 创建一个用户名输入框
        self.login_info = Label(text="用户名:")
        self.login_info.place(x=200, y=145)
        self.user_name = StringVar()
        self.user_name_entry = Entry(self.root, textvariable=self.user_name)
        self.user_name_entry.place(x=250, y=150, width=200, height=30)
        # 创建一个密码输入框
        self.login_info_2 = Label(text="密码:")
        self.login_info_2.place(x=200, y=195)
        self.user_password = StringVar()
        self.user_password_entry = Entry(self.root, textvariable=self.user_password, show="*")
        self.user_password_entry.place(x=250, y=190, width=200, height=30)
        # 创建一个登陆按钮
        self.login_button = Button(self.root, text="登陆", command=self.login_button_click, activeforeground='blue')
        self.login_button.place(x=315, y=240, width=75, height=30)
        logging.info('login - 创建成功')

    @property
    # 顶部操作菜单
    def menu(self):
        # 菜单父容器，参数写窗口
        mainmenu = Menu(self.root)
        # 菜单子容器
        menu_contents = Menu(mainmenu)
        # 菜单项
        mainmenu.add_cascade(label="目录", menu=menu_contents)
        # 菜单项的子项
        menu_contents.add_command(label="登陆", command=self.login)
        menu_contents.add_command(label="查询", command=self.search.show_info)
        menu_contents.add_command(label="增加", command=self.input.create_page)
        menu_contents.add_command(label="删除", command=self.delete.create_page)
        menu_contents.add_command(label="修改", command=self.change.create_page)
        menu_contents.add_separator()  # 分割线
        menu_contents.add_command(label="退出", command=self.root.destroy)
        self.root.config(menu=mainmenu)
        return None

    @property
    def menu2(self):
        # 菜单父容器，参数写窗口
        mainmenu = Menu(self.root)
        # 菜单子容器
        menu_contents = Menu(mainmenu)
        # 菜单项
        mainmenu.add_cascade(label="目录", menu=menu_contents)
        # 菜单项的子项
        menu_contents.add_command(label="登陆", command=self.login)
        menu_contents.add_command(label="查询", command=self.search.show_info)
        menu_contents.add_command(label="按名字查找", command=self.find.create_page)
        menu_contents.add_separator()  # 分割线
        menu_contents.add_command(label="退出", command=self.root.destroy)
        self.root.config(menu=mainmenu)
        return None

    # 判断登陆成功与否，类方法
    @classmethod
    def login_decide(cls, user_name, user_password):
        # 判断用户名是否存在
        result = cls.__user_info.get(user_name, None)
        logging.info('login_decide - 判断函数运行成功')
        # 验证密码是否正确
        if result is None:
            return False
        elif result == user_password:
            if user_name == 'Admin':
                return 'Admin'
            else:
                return True

    @staticmethod
    # 登陆成功子窗体
    def login_success():
        messagebox.showinfo("登陆成功", "登陆成功")
        logging.info("login_success - 登陆成功窗口创建成功")

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    # 登陆按钮点击事件
    def login_button_click(self):
        # get获取用户名和密码
        user_name = self.user_name.get()
        user_password = self.user_password.get()
        # 传参判断登陆成功与否
        if self.login_decide(user_name, user_password):
            print(self.login_decide(user_name, user_password))
            if self.login_decide(user_name, user_password) == 'Admin':
                self.login_success()
                self.destroy_all()
                logging.info("login_button_click - 登陆成功 - Admin")
                self.ua = False
                self.search.show_info()
            else:
                self.login_success()
                self.destroy_all()
                logging.info("login_button_click - 登陆成功 - stu")
                self.ua = True
                self.search.show_info()

        else:
            messagebox.showwarning('警告', '用户名或密码错误')

    # 主循环
    def main(self):
        self.root.mainloop()


# 查询类
class Search:
    def __init__(self, main_window):
        self.root = main_window.root
        self.main = main_window
        self.db = StudentsDB()

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    def show_info(self):
        self.destroy_all()
        self.db.__init__()
        print(self.main.ua)
        if not self.main.ua:
            temp = self.main.menu
        else:
            temp = self.main.menu2
        lb1 = Label(self.root, text='名字：            语文：            数学：            英语：', font=('黑体', 15))
        lb1.pack()
        msg = ''
        for i in self.db.students:
            msg += f'\n{i["name"]}             {i["chinese"]}             {i["math"]}             {i["english"]}'
        lb2 = Label(self.root, text=msg, font=("黑体", 15))
        lb2.pack()
        update_button = Button(self.root, text="刷新", command=self.show_info, activeforeground='blue')
        update_button.pack()
        logging.info('search - show_info - 查询窗口构建成功')


# 增加类
class InputFrame:  # 继承Frame类
    def __init__(self, main):
        self.root = main.root  # 定义内部变量root
        self.main = main
        self.db = StudentsDB()
        self.name = StringVar()
        self.math = StringVar()
        self.chinese = StringVar()
        self.english = StringVar()
        self.status = StringVar()

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    def create_page(self):
        self.destroy_all()
        if not self.main.ua:
            temp = self.main.menu
        else:
            temp = self.main.menu2
        Label(self.root).pack()
        Label(self.root, text='姓 名: ').pack()
        Entry(self.root, textvariable=self.name).pack()
        Label(self.root, text='数 学: ').pack()
        Entry(self.root, textvariable=self.math).pack()
        Label(self.root, text='语 文: ').pack()
        Entry(self.root, textvariable=self.chinese).pack()
        Label(self.root, text='英 语: ').pack()
        Entry(self.root, textvariable=self.english).pack()
        Button(self.root, text='录入', command=self.recode_student).pack()
        Label(self.root, textvariable=self.status).pack()
        logging.info('InputFrame - 增加窗口创建成功')

    def recode_student(self):
        student = {
            'name': self.name.get(),
            'math': self.math.get(),
            'chinese': self.chinese.get(),
            'english': self.english.get(),
        }
        self.db.insert(student)
        self.status.set('插入数据成功')
        self._clear_avr()

    def _clear_avr(self):
        self.name.set("")
        self.math.set("")
        self.chinese.set("")
        self.english.set("")


# 删除
class DeleteFrame:
    def __init__(self, main):
        self.root = main.root  # 定义内部变量root
        self.main = main
        self.db = StudentsDB()
        Label(self.root, text='删除数据').pack()
        self.status = StringVar()
        self.v1 = StringVar()

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    def create_page(self):
        self.destroy_all()
        if not self.main.ua:
            temp = self.main.menu
        else:
            temp = self.main.menu2
        Label(self.root, text='根据名字删除信息').pack()
        e1 = Entry(self.root, textvariable=self.v1)
        e1.pack()

        Button(self.root, text='删除', command=self._delete).pack()
        Label(self.root, textvariable=self.status).pack()
        logging.info('Delete - 删除窗口创建成功')

    def _delete(self):
        name = self.v1.get()
        print(name)
        r = self.db.delete_by_name(name)
        if r:
            self.status.set(f'{name} 已经被删除')
            self.v1.set("")
        else:
            self.status.set(f'{name} 不存在')


# 修改
class ChangeFrame:
    def __init__(self, main):
        self.root = main.root  # 定义内部变量root
        self.main = main
        self.db = StudentsDB()
        Label(self.root, text='修改界面').pack()
        self.status = StringVar()
        self.name = StringVar()
        self.math = StringVar()
        self.chinese = StringVar()
        self.english = StringVar()

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    def create_page(self):
        self.destroy_all()
        if not self.main.ua:
            temp = self.main.menu
        else:
            temp = self.main.menu2
        Label(self.root).pack()
        Label(self.root, text='姓 名: ').pack()
        Entry(self.root, textvariable=self.name).pack()
        Label(self.root, text='数 学: ').pack()
        Entry(self.root, textvariable=self.math).pack()
        Label(self.root, text='语 文: ').pack()
        Entry(self.root, textvariable=self.chinese).pack()
        Label(self.root, text='英 语: ').pack()
        Entry(self.root, textvariable=self.english).pack()
        Button(self.root, text='查询', command=self._search).pack()
        Button(self.root, text='修改', command=self._change).pack()
        Label(self.root, textvariable=self.status).pack()
        logging.info('Change — 修改窗口创建成功')

    def _search(self):
        name = self.name.get()
        student = self.db.search_by_name(name)
        if student is None:
            self.status.set(f'没有 {name} 同学的信息')
        else:
            self.math.set(student['math'])
            self.chinese.set(student['chinese'])
            self.english.set(student['english'])
            self.status.set(f'查询到 {name} 同学的信息')

    def _change(self):
        name = self.name.get()
        math = self.math.get()
        chinese = self.chinese.get()
        english = self.english.get()
        stu = {
            'name': name,
            'math': math,
            'chinese': chinese,
            'english': english,
        }
        r = self.db.update(stu)
        if r:
            self.status.set(f'{name} 同学的信息更新完毕')
        else:
            self.status.set(f'{name} 同学的信息更新失败')


# 查
class Find:
    def __init__(self, main):
        self.root = main.root  # 定义内部变量root
        self.main = main
        self.db = StudentsDB()
        Label(self.root, text='学生查找界面').pack()
        self.status = StringVar()
        self.name = StringVar()
        self.math = StringVar()
        self.chinese = StringVar()
        self.english = StringVar()

    # 删除窗口所有控件
    def destroy_all(self):
        # winfo_children() 返回一个列表，列表中包含窗口中所有的控件
        __list = self.root.winfo_children()
        for item in __list:
            item.destroy()

    def create_page(self):
        self.destroy_all()
        if not self.main.ua:
            temp = self.main.menu
        else:
            temp = self.main.menu2
        Label(self.root).pack()
        Label(self.root, text='姓 名: ').pack()
        Entry(self.root, textvariable=self.name).pack()
        Button(self.root, text='查询', command=self._search).pack()
        Label(self.root, textvariable=self.status).pack()
        logging.info('Find — 查找窗口创建成功')

    def _search(self):
        name = self.name.get()
        student = self.db.search_by_name(name)
        if student is None:
            self.status.set(f'没有 {name} 同学的信息')
        else:
            self.math.set(student['math'])
            self.chinese.set(student['chinese'])
            self.english.set(student['english'])
            self.status.set(f'查询到 {name} 同学的信息\n{student}')


# 读取数据修改数据
class StudentsDB:
    def __init__(self):
        self.students = []
        self.temp = []
        try:
            self._load_students_data()
        except Exception as e:
            logging.error(e)
            with open('students.json', mode='w', encoding='utf-8') as f:
                text = json.dumps('', ensure_ascii=False)
                f.write(text)

    def insert(self, student):
        with open('students.json', mode='r', encoding='utf-8') as f:
            text = f.read()
            self.temp = json.loads(text)
        with open('students.json', mode='w', encoding='utf-8') as f:
            self.temp.append(student)
            self.temp = json.dumps(self.temp, ensure_ascii=False)
            f.write(self.temp)

    def all(self):
        return self.students

    def delete_by_name(self, name):
        status = False
        with open('students.json', mode='r', encoding='utf-8') as f:
            text = f.read()
            self.temp = json.loads(text)
        with open('students.json', mode='w', encoding='utf-8') as f:
            for names in self.temp:
                if names["name"] == name:
                    self.temp.remove(names)
                else:
                    status = True
            self.temp = json.dumps(self.temp, ensure_ascii=False)
            f.write(self.temp)
        return status

    def search_by_name(self, name):
        for student in self.students:
            if name == student['name']:
                return student
        else:
            return None

    def update(self, stu):
        status = False
        with open('students.json', mode='r', encoding='utf-8') as f:
            text = f.read()
            self.temp = json.loads(text)
        with open('students.json', mode='w', encoding='utf-8') as f:
            for names in self.temp:
                if names["name"] == stu["name"]:
                    self.temp[self.temp.index(names)] = stu
                else:
                    status = True
            self.temp = json.dumps(self.temp, ensure_ascii=False)
            f.write(self.temp)
        return status

    def _load_students_data(self):
        with open('students.json', mode='r', encoding='utf-8') as f:
            text = f.read()
        if text:
            self.students = json.loads(text)

    def save_data(self):
        with open('students.json', mode='w', encoding='utf-8') as f:
            text = json.dumps(self.students, ensure_ascii=False)
            f.write(text)


if __name__ == "__main__":
    mywindow = Login()
    mywindow.main()
