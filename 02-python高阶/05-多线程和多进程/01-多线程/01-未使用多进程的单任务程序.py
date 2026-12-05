"""

  实现 一个人  在吃东西的同时在学习
"""

import time
# 定义函数
def eat():
    for i in range(1,6):
        print(f'正在吃第{i}个饼干！')
        time.sleep(0.1) # 设置一个耗时

def study():
    for i in range(1,6):
        print(f'正在背第{i}个单词！！')
        time.sleep(0.1) # 背一个单词的时间

if __name__ == '__main__': # 开启一个主进程！！！
    # 调用函数  主进程中调用函数 --- 只有一个进程 这个单进程程序(单任务程序)
    eat()
    study()