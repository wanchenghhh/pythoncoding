"""
   介绍一下 线程对象创建时的参数列表
"""
"""

threading.Thread() 
  介绍一下 线程对象创建时的参数列表  关键字传参方式
    target = 执行的任务 函数名  
    name = 给子线程设置名字
   还有两个参数 是服务于 任务函数的传参
    args  以元组形式 将参数传递到 子任务函数上
    kwargs 以字典形式 将参数传递  子任务函数上

"""
import threading
import time


# 定义函数
def eat(x, y):
    for i in range(x, y):
        print(f'正在吃第{i}个饼干！')
        time.sleep(0.1)  # 设置一个耗时


def study(b):
    for i in range(1, b):
        print(f'正在背第{i}个单词！！')
        time.sleep(0.1)  # 背一个单词的时间


if __name__ == '__main__':  # 开启一个主进程！！！ 带了主线程
    # 创建子线程
    t1 = threading.Thread(target=eat, args=(1, 10))
    # 创建一个子线程 执行学习的          # kwargs
    t2 = threading.Thread(target=study, kwargs={'b': 10})

    # 启动吃线程
    t1.start()
    # 启动学线程
    t2.start()