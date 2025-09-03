# 打印列表组合，将第二个大于等于2的值打印,将每个值添加到列表中
lists = []
for x in range(3):
	for y in range(3):
		if y >= 2:
			lists.append([x, y])
print(lists)
# 使用列表解析式来进行打印
# [ expression for i in iterable if ...]  #列表解析式的格式
print([[x, y] for x in range(3) for y in range(3) if y >= 2])

print([[i, j] for i in range(3) if i >= 2 for j in range(3) if j >= 2])
# 展开上面的列表解析式
for i in range(3):
	if i >= 2:
		for j in range(3):
			if j >= 2:
				print(list([i, j]))
