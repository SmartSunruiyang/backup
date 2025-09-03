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
        print(f'{"-" * 40}\n监听进程结束')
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
    mouse.scroll(0, 1)  # 滚轮向上滚动一格


# 主函数
def main(times):
    print('倒计时5s，给点准备时间')
    time.sleep(5)
    print('开始自动改价~')
    for i in range(times):
        mouse_click()
        time.sleep(0.1)
    print('点击完毕，按esc程序结束')

def calculate_prices(original_price, target_price):
    scroll_times = (target_price*100)-(original_price*100)
    return scroll_times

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
        original_price = float(input('请输入原始价格: '))
        target_price = float(input('请输入目标价格: '))
        times = calculate_prices(original_price, target_price)
        print(f'{"-" * 40}\n开始进程!(按esc以结束进程)')
        start_time = time.time()
    except ValueError:
        print('请输入数字！')
    else:
        # 创建进程1,2
        p1 = multiprocessing.Process(target=main_keyboard)
        p2 = multiprocessing.Process(target=main, args=(times,))
        # 启动进程1,2
        p1.start()
        p2.start()
        # 如果p1子进程结束, p2进程就结束
        p1.join()
        p2.terminate()
        p2.join()
        print('程序结束~')
