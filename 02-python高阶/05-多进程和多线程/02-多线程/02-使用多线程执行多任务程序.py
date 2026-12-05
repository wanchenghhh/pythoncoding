"""

  实现 一个人  在吃东西的同时在学习
"""
"""
  实现线程启动的方式
   1:导包  import threading 导入 线程包
   2:实例化线程对象 线程对象 =  threading.Thread(target=任务函数名)
   3:开启线程  线程对象.start()
"""

import threading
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
    # 默认是主线程

    # 创建一个子线程 执行吃任务的  参数使用关键字传参target 当前线程要执行的目标任务
    t1 = threading.Thread(target=eat)
    # 创建一个子进程 执行学习的
    t2 = threading.Thread(target=study)

    # 启动吃线程
    t1.start()
    # 启动学线程
    t2.start()