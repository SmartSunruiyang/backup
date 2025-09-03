from psutil import disk_partitions
from shutil import copytree
from time import sleep


absolute_path = input('请输入目标路径：')
number = 1

while True:
    sleep(2)
    # 检查所有驱动器
    for item in disk_partitions():
        # 发现可移动驱动器
        if 'removable' in item.opts:
            driver = item.device
            # 输出可移动驱动器符号
            print('Found USB disk:', driver)
            try:
                # 复制U盘根目录，到电脑指定位置
                print('Process begin...')
                absolute_path += str(number)
                copytree(driver, rf'{absolute_path}')
                print(f'Process finished | path: {absolute_path}')
                number += 1
            except Exception as e:
                print(e)

            # 循环监测U盘是否拔出，拔出就退出当前循环
            while True:
                disk_list = []
                sleep(2)
                for i in disk_partitions():
                    disk_list.append(i.opts)
                if item.opts not in disk_list:
                    print("USB disk unplugged")
                    break