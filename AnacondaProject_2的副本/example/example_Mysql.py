import pymysql

# 这是一个动态字典
data_dict = {
    'id': '20220420',
    'name': 'DJY',
    'age': 14,
    'gender': 'girl'
}
tabel = 'students'
# 创造键
keys = ', '.join(data_dict.keys())
print(keys)
# 创造跟值等数量的占位符
values = ', '.join(['%s'] * len(data_dict.values()))
print(values)
# 这里来创建一个update的格式
update_list = []
for key in data_dict.keys():
    update_list.append(f'{key} = %s')
update = ', '.join(update_list)
print(update)
# 参数db是创建后数据库的名字。
db = pymysql.connect(host='localhost', user='root', password='12345678', port=3306, db='spiders')
cursor = db.cursor()
# 下面的sql语句表示往students中插入几个值，%s是占位符，在execute里用元组传过来就好了
# 用这样的方式传入字典，可以有动态的效果，ON...表示如果主键重复，那么就更新数据
sql = f'INSERT INTO {tabel}({keys}) values({values}) ON DUPLICATE KEY UPDATE '
sql += update
print(sql)
condition = 'gender = "None"'
condition2 = 'age <= 15'  # 表示查询age小于等于15的数据
del_sql = f'DELETE FROM {tabel} WHERE {condition}'
print(del_sql)
find_sql = f'SELECT * FROM {tabel} WHERE {condition2}'
print(find_sql)
try:
    cursor.execute(sql, tuple(data_dict.values())*2)  # 因为有六个占位符，所以*2
    cursor.execute(del_sql)
    cursor.execute(find_sql)
    # fetchone是查询第一条，fetchall是查询所有, 返回是元组，如果没有条目就返回None
    # sql内部有一个偏移指针，最开始是指向第一条数据，当我们使用一次fetchone方法，偏移指针就会偏移到下一条数据
    first_data = cursor.fetchone()
    print(first_data)
    total_data = cursor.fetchall()  # 调用了一次fetchone指针向后偏移所以现在是第二条到最后一条
    print(total_data)
    # 在插入数据中commit才是真正提交操作sql的语句
    db.commit()
except Exception as e:
    print(e)
    # 如果发生了错误，就回溯，就像什么都没有发生过。
    db.rollback()
finally:
    db.close()


