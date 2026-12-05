"""

  实现 一个人  在吃东西的同时在学习
"""
"""
  实现进程启动的方式
   1:导包  import multiprocessing 导入 进程包
   2:实例化进程对象 进程对象 =  multiprocessing.Process()
   3:开启进程  进程对象.start()
"""

import multiprocessing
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
    # 创建一个子进程 执行吃任务的  参数使用关键字传参target 当前进程要执行的目标任务
    p1 = multiprocessing.Process(target=eat)
    # 创建一个子进程 执行学习的
    p2 = multiprocessing.Process(target=study)

    # 启动吃进程
    p1.start()
    # 启动学进程
    p2.start()