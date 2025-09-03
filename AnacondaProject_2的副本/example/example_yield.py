# 多层嵌套的列表
num_list = [1, [2, [3, 'end'], 5], 6]


# 展开嵌套列表的生成器函数（递归）
def flatten(nested_list):
    for item in nested_list:
        if isinstance(item, list):
            # yield from flatten(item)就相当于for item in flatten(item): yield item
            yield from flatten(item)
        else:
            # 每次遇到yield函数就会返回一个值，并且暂停执行后面的代码，当函数外部调用next()函数时，就会从yield函数中恢复执行
            yield item


# 遍历生成器函数时for循环底层在不断的调用next()函数，直到遇到StopIteration异常，list构造函数可以将所有可迭代对象转换成list
print(list(flatten(num_list)))
# 如果当调用next方法时生成器函数结束(遇到空的return语句或是到达函数体末尾)，则这次next方法的调用将抛出StopIteration异常(即for循环的终止条件)
# 如果调用next方法时生成器函数没有结束，则这次next方法的调用将返回遇到的yield的值，并且恢复生成器继续运行(即for循环的迭代条件)
for f in flatten(num_list):
    print(f)
