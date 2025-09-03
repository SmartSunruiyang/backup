from pynput.mouse import Controller as mouse_Control
from pynput.mouse import Button as mouse_Button
from pynput.keyboard import Key, Listener
import multiprocessing
import time

'''
    create by Ruiyang : 2022/5/17
'''


# 监听按压
def on_press(key):
    try:
        print("正在按压:", format(key.char))
    except AttributeError:
        print("正在按压:", format(key))


# 监听释放
def on_release(key):
    if key == Key.esc:
        print(f'{"-"*40}\n监听进程结束')
        # 停止监听
        return False


# 开始监听
def start_listen():
    with Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()


def main_keyboard():
    # 开始监听,按esc退出监听
    start_listen()


# 鼠标的控制函数
def mouse_click():
    mouse = mouse_Control()  # 获取鼠标管理员权限
    mouse.click(mouse_Button.left)


# 主函数
def main(times):
    print('倒计时5s，给点准备时间')
    time.sleep(5)
    print('开始自动点击~')
    for i in range(times//10000):
        for j in range(10000):
            mouse_click()
            time.sleep(0.003)
        time.sleep(0.1)
    print('点击完毕，按esc程序结束')


# 预估主函数完成所需要的时间
def estimate_time(times):
    out_time = (times//10000) * 0.1 + (times * 0.003)
    print('预估完成时间：', out_time, 's')
    print('点击速度：', times//out_time, '次/s')


if __name__ == '__main__':
    msg = '''
                                                                               
  ,---.            ,--.               ,--.   ,--.                              
 /  O  \ ,--.,--.,-'  '-. ,---.       |   `.'   | ,---. ,--.,--. ,---.  ,---.  
|  .-.  ||  ||  |'-.  .-'| .-. |      |  |'.'|  || .-. ||  ||  |(  .-' | .-. : 
|  | |  |'  ''  '  |  |  ' '-' ',----.|  |   |  |' '-' ''  ''  '.-'  `)\   --. 
`--' `--' `----'   `--'   `---' '----'`--'   `--' `---'  `----' `----'  `----' 
                                                                               
                                                                                    '''
    print(f'{msg}\n正在开启鼠标点击......')
    try:
        times_input = int(input('请输入点击次数: '))
        estimate_time(times_input)
        print(f'{"-"*40}\n开始进程!(按esc以结束进程)')
        start_time = time.time()
    except ValueError:
        print('请输入数字！')
    else:
        # 创建进程1,2
        p1 = multiprocessing.Process(target=main_keyboard)
        p2 = multiprocessing.Process(target=main, args=(times_input,))
        # 启动进程1,2
        p1.start()
        p2.start()
        # 如果p1子进程结束, p2进程就结束
        p1.join()
        p2.terminate()
        p2.join()
        print('程序结束~')
        print(f'程序运行时间：{time.time() - start_time}s， 共点击约为：{300 * (time.time() - start_time)}次')
