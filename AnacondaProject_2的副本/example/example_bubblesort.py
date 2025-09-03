def max_pairwise_distance(num_list):
    # bubble sort 函数
    for j in range(len(num_list) - 1):  # 外循环次数是要排序的数字个数减去1
        for i in range(len(num_list) - 1 - j):  # 内循环的次数是外循环次数由大到小排列
            if num_list[i] < num_list[i + 1]:  # 用i的值替换掉列表索引值
                num_list[i], num_list[i + 1] = num_list[i + 1], num_list[i]
    # 返回最大值减去最小值
    return num_list[0] - num_list[-1]


print(max_pairwise_distance([44, 2]))
