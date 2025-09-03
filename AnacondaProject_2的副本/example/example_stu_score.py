from openpyxl import Workbook
from openpyxl.styles import Font

# 设置文件
addr = "成绩.xlsx"
# 打开文件
# 实例化
wb = Workbook()
# 激活 worksheet
ws = wb.active
# 字体
font = Font(color='FF0000')
font2 = Font(color='8A2BE2')
font3 = Font(color='00C957')
# 各种默认的变量
ws.title = "成绩"
# 列表
none_list = []
status_list = []
none_list2 = []
status_list2 = []
# 字符串
string = ''
string2 = ''
# 准备写入的数据
info_dict = {
    '孙睿阳': [90, 65, 52, 55, 45],
    '孙婼溪': [85, 86, '未批改', 75, 65],
    '徐浩文': [80, 37, 84, 80, 40],
    '阴芷汛': [85, '缺席', '缺席', '缺席', '缺席'],
    '支元浩': [65, '未批改', '缺席', 30, '未批改'],
    '陈若涵': ['缺席', '缺席', 82, 65, 35],
    '周开元': [20, '缺席', '缺席', 5, 20],
    '崔益鸣': [90, 55, 82, 75, 40],
    '李彦辉': [30, 35, '缺席', 30, 35],
    '张铭': [85, 83, 54, 65, 65],
    '赵奕诚': ['缺席', '缺席', '缺席', '缺席', '缺席'],
    '贺扬': [90, 86, 80, '未批改', 45],
    '殷玥': [75, '未批改', 6, '未批改', 20],
    '孟思远': ['缺席', 76, 50, 55, 40],
    '贺佳雯': [70, 50, 74, 65, 40],
}


# 检查信息的函数
def check_data():
    not_entry = []
    # 检测一下每个同学成绩列表的长度是否等于5
    for key, value in info_dict.items():
        if len(value) != len(info_dict['孙睿阳']):
            not_entry.append(key)
    return not_entry


# 写入信息的函数
def write_data():
    info_list = ['姓名']
    for i in range(1, len(info_dict['孙睿阳']) + 1):
        info_list.append(f'第{i}次默写')
    # 第一行输入标题
    ws.append(info_list)

    # 输入分数
    for name, score in info_dict.items():
        content = [name, *score]
        ws.append(content)
    # 获取最大行
    row_max = ws.max_row
    # 获取最大列
    con_max = ws.max_column
    # 判断每一行的成绩是否大于80，如果小于80就将其字体设为红色
    for row in range(2, row_max + 1):
        for col in range(2, con_max + 1):
            if isinstance(ws.cell(row=row, column=col).value, int):
                if ws.cell(row=row, column=col).value < 80:
                    ws.cell(row=row, column=col).font = font
            else:
                if ws.cell(row=row, column=col).value == '未批改':
                    ws.cell(row=row, column=col).font = font3
                    none_list2.append(ws.cell(row=row, column=1).value)
                    none_list2.append(ws.cell(row=1, column=col).value)
                else:
                    ws.cell(row=row, column=col).font = font2
                    none_list.append(ws.cell(row=row, column=1).value)
                    none_list.append(ws.cell(row=1, column=col).value)
    # 保存，save（必须要写文件名（绝对地址）默认 py 同级目录下，只支持 xlsx 格式）
    wb.save(addr)


# 预览信息的函数
def print_info():
    global string, string2
    # 把上面写入内容打印在控制台
    for j in ws.rows:  # we.rows 获取每一行数据
        for n in j:
            print(n.value, end="\t")   # n.value 获取单元格的值
        print()
    print()

    for item in none_list2:
        if len(item) > 3:
            string += f':{item}\t'
        else:
            string += f'{item}'
    for item2 in none_list:
        if len(item2) > 3:
            string2 += f':{item2}\t'
        else:
            string2 += f'{item2}'
    print('未被批改的人：\n' + string + '\n')
    print('默写缺席的人：\n' + string2)


def main():
    # 写入并且预览信息
    write_data()
    print_info()

if __name__ == '__main__':
    # print(check_data())
    main()

