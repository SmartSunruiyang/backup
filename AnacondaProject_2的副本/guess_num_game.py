import random
import os


class Game:
    # 构造函数，传入用户的数据。
    def __init__(self, limit):
        self.data = 0
        self.history = 0
        self.__ai_num = random.randint(1, limit)
        self.user_num = None

    @ property
    # 判断用户输入是否与ai相同
    def decide(self):
        if self.__ai_num == self.user_num:
            return 'OK!'
        elif self.user_num > self.__ai_num:
            return 'you is bigger than ai'
        else:
            return 'you is smaller than ai'

    # 输出ai的数字与用户的数字和判断结果
    def output(self):
        print(f'user: {self.user_num}, situation: {self.decide}\n{"~"*50}')

    # 获取用户输入的数字
    def get_user_num(self):
        while True:
            try:
                self.user_num = int(input('please input a number: '))
                return self.user_num
            except ValueError:
                print('tips: please input a number!')
                continue

    # 把用户的猜对数字用的局数记录下来
    def save_data(self):
        if self.data < self.history:
            try:
                with open('data.txt', 'w') as f:
                    f.write(str(self.data))
                print('save success!')
                return self.data
            except Exception as e:
                print(e)
                return self.data

    # 读取用户的猜对数字用的局数
    def read_data(self):
        try:
            # 判断文件是否存在
            if os.path.exists('data.txt'):
                with open('data.txt', 'r') as f:
                    self.history = int(f.read())
                    return self.history
            else:
                with open('data.txt', 'w+') as f:
                    f.write(str(99999))
                    return 99999

        except FileNotFoundError:
            self.history = self.data
            return self.history

    # 主循环
    def main(self):
        while True:
            self.get_user_num()
            if self.decide == 'OK!':
                self.read_data()
                print(f'\nyou win!\ntimes: {self.data}, record: {self.history}')
                self.save_data()
                if input('continue? y/n: ').lower() == 'n':
                    print('bye!')
                    break
            else:
                self.output()
                self.data += 1


game = Game(100)
game.main()
