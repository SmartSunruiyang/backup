import easygui as eg        #模块导入
import random
#学号抽取模块
result = eg.buttonbox(msg= '开始随机生成', title='随机生成器', choices=('Cancel', 'ok', '语文抽取'))
if result == 'ok':
    result_classTitle = eg.buttonbox(msg='是否要选择班级？', title='随机生成器', choices=('No', 'Yes'))
    if result_classTitle == 'Yes':
        NUM_2 = eg.enterbox(msg='输入班级的最大个数', title='随机数生成器', default='', strip=True, image=None, root=None)
        NUM_3 = int(NUM_2)
        ran_class = random.randint(1, NUM_3)
        NUM = eg.enterbox(msg='输入班级的最大人数', title='随机数生成器', default='', strip=True, image=None, root=None)
        NUM_4 = int(NUM)
        ran_stu = random.randint(1, NUM_4)
        msg_total = ran_class, '班', ran_stu, '号'
        result_class = eg.buttonbox(msg=msg_total, title='随机生成器', choices=('exit', 'again'))
        if result_class == 'again':
            again = 1
        else:
            exit()
        while True:
            if again == 1:
                ran_class = random.randint(1, NUM_3)
                ran_stu = random.randint(1, NUM_4)
                msg_total = ran_class, '班', ran_stu, '号'
                result_class = eg.buttonbox(msg=msg_total, title='随机生成器', choices=('exit', 'again'))
                if result_class == 'again':
                    again = 1
                else:
                    break
#随机数抽取模块
    else:
        Msg = '请输入取值范围'
        Title = '随机数生成器'
        Fields = ['最小值', '最大值']
        reult_random = eg.multenterbox(Msg, Title, Fields, values=['', ''])
        begin = int(reult_random[0])
        end = int(reult_random[1])

        num_1 = random.randint(begin, end)
        str(num_1)
        result_num = eg.buttonbox(msg=num_1, title='随机生成器', choices=('exit', 'again'))
        if result_num == 'again':
            again_1 = 1
        else:
            exit()
        while True:
            num_1 = random.randint(begin, end)
            result_num = eg.buttonbox(msg=num_1, title='随机生成器', choices=('exit', 'again'))
            if result_num == 'again':
                again_1 = 1
            else:
                break
elif result == '语文抽取':             #语文课抽取模块
    result_CN = eg.buttonbox(msg='是否需要批量抽取', title='随机生成器', choices=('Yes', 'No'))
    if result_CN == 'Yes':
        list_class1 = ['阴芷汛', '张桐祯', '桑韵嘉', '刘嘉婞', '张静', '支元浩', '李彦辉', '徐浩文', '余振洋', '吴恺文', '黄天誉', '卢页知', '容辰宇', '阎妮', '张承皓', '王子藤', '陈若涵', '杨嘉雨', '刘莉', '崔益鸣', '张文豪', '程慧娇', '贺佳雯']
        list_class2 = ['谢俊', '南艺智', '唐宸', '董欣玥', '杨逸轩', '朱嵩旭', '毛威', '张晓萌', '朱瀚琪', '贺杨', '朱涵劲', '周开元', '龚睿琪', '戴黄茜', '丁静怡', '孙睿阳', '赵奕诚', '陶书元', '殷玥', '黄咏琪', '张铭', '孟思远', '孙婼熙']
        list_stu1 = []
        list_stu2 = []
        def select():
            global result_CNR
            result_CN1 = eg.enterbox(msg='请输入一次性抽取的(1)班人数', title='随机数生成器', default='', strip=True, image=None, root=None)
            result_CN2 = eg.enterbox(msg='请输入一次性抽取的(2)班人数', title='随机数生成器', default='', strip=True, image=None, root=None)
            result_CN1int = int(result_CN1)
            result_CN2int = int(result_CN2)
            for i in range(result_CN1int):
                ran_CN = random.choice(list_class1)
                list_stu1.append(ran_CN)
                list_class1.remove(ran_CN)
            for j in range(result_CN2int):
                ran_CN2 = random.choice(list_class2)
                list_stu2.append(ran_CN2)
                list_class2.remove(ran_CN2)
            msg_CN = '一班', list_stu1
            msg_CN2 = '二班', list_stu2
            result_CNR = eg.msgbox(msg=msg_CN, ok_button='ok', image=None, root=None)
            result_CNR = eg.buttonbox(msg=msg_CN2, title='随机生成器', choices=('exit', 'again'))

        select()
        while True:
            list_class1 = ['阴芷汛', '张桐祯', '桑韵嘉', '刘嘉婞', '张静', '支元浩', '李彦辉', '徐浩文', '余振洋', '吴恺文', '黄天誉', '卢页知', '容辰宇', '阎妮', '张承皓', '王子藤', '陈若涵', '杨嘉雨', '刘莉', '崔益鸣', '张文豪', '程慧娇', '贺佳雯']
            list_class2 = ['谢俊', '南艺智', '唐宸', '董欣玥', '杨逸轩', '朱嵩旭', '毛威', '张晓萌', '朱瀚琪', '贺杨', '朱涵劲', '周开元', '龚睿琪', '戴黄茜', '丁静怡', '孙睿阳', '赵奕诚', '陶书元', '殷玥', '黄咏琪', '张铭', '孟思远', '孙婼熙']
            list_stu1 = []
            list_stu2 = []
            if result_CNR == 'again':
                select()
            else:
                exit(0)
    else:
        list_class1 = ['阴芷汛', '张桐祯', '桑韵嘉', '刘嘉婞', '张静', '支元浩', '李彦辉', '徐浩文', '余振洋', '吴恺文', '黄天誉', '卢页知', '容辰宇', '阎妮', '张承皓', '王子藤', '陈若涵', '杨嘉雨', '刘莉', '崔益鸣', '张文豪', '程慧娇', '贺佳雯']
        list_class2 = ['谢俊', '南艺智', '唐宸', '董欣玥', '杨逸轩', '朱嵩旭', '毛威', '张晓萌', '朱瀚琪', '贺杨', '朱涵劲', '周开元', '龚睿琪', '戴黄茜', '丁静怡', '孙睿阳', '赵奕诚', '陶书元', '殷玥', '黄咏琪', '张铭', '孟思远', '孙婼熙']

        while True:
            ran_CN = random.choice(list_class1)
            list_class1.remove(ran_CN)
            ran_CN2 = random.choice(list_class2)
            list_class2.remove(ran_CN2)
            msg_CN = '一班:', ran_CN, '二班:', ran_CN2
            result_CNR = eg.buttonbox(msg=msg_CN, title='随机生成器', choices=('exit', 'again'))
            if result_CNR == 'exit':
                exit(0)

