import pandas as pd
df = pd.read_csv('example.csv')   # 读取csv文件

print(df['week'])     # 输出week这一列的数据
print(df.ix[1])       # 输出第二行数据（下标是从0开始的）
print(df.iloc[:, 1:4])   # 输出第二到第四列的数据但是只可以通过序列取，不能通过列名, (:表示所有行)
print(df.ix[:, ['LEASETIME', 'SHEDID']])   # 通过列名取出数据
print(df.ix[:, [1, 5]])  # 取出第二行和第六行数据（下标是从0开始的）
print(df.ix[5, 1])  # 输出第六行第二列的数据（下标是从0开始的）

df.head(10)  # 取出前十行数据
df.tail(10)  # 取出后十行数据（从后往前数）
print(df[df.week == 0])   # 将week这列等于0的全部取出来
print(df[(df.week == 0) & (df.SHEDID == 8)])  # 将week这一列等于0且SHEDID这一列等于8的数据全部取出（与或非）
num_list = ['3', '4']
print(df[df.week.isin(num_list)])   # 输出week这一列满足是‘3’或‘4’的所有数
df.sort_values(by='week', ascending=True)  # 以week这一列从小到大排序
df['a'] = 1  # 添加a这一列的值全部为1，也可以让他等于一个列表，但列表的长度必须与行数相等
del df['a']  # 删除a这一列
df.drop_duplicates()  # 删除重复的行
df.drop_duplicates(subset=['week'], inplace=False)  # 删除week这一列重复的行, inplace=False表示在不在原数据上进行操作，默认是False
df.drop_duplicates(subset=['week'], keep='last')  # 删除week这一列重复的行，但是保留最后一行
df.drop_duplicates(subset=['week'], keep=False)  # 删除week这一列重复的行，但是保留最后一行
df.drop_duplicates(subset=['week'], keep='first')  # 删除week这一列重复的行，但是保留第一行
df.dropna()  # 删除有空值的行
df.dropna(subset=['week'])  # 删除week这一列有空值的行
df.dropna(axis=0, how='any', inplace=False)  # how='any'表示只要有空值就删这一行，'all'就是全部都为空值才删, axis=0表示行，axis=1表示列
df.dropna(subset=['week'], thresh=2)  # 删除week这一列有两个以上空值的行
df.dropna(subset=['week'], thresh=2, how='all')  # 删除week这一列全为空值或者有两个以上空值的行
df.dropna(subset=['week'], how='any')  # 删除week这一列有空值的行

