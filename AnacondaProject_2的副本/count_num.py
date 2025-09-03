import time
import os


def count_num(times):
    for i in range(times):
        os.system(f"say {times - i}")
        time.sleep(0.8)
        print(times - i)
    os.system(f"say 'counting has finished'")


if __name__ == "__main__":
    count_num(int(input("输入倒计时次数：")))

