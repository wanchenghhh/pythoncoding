"""
   介绍一下 进程对象创建时的参数列表
"""
"""
  实现进程启动的方式
   1:导包  import multiprocessing 导入 进程包
   2:实例化进程对象 进程对象 =  multiprocessing.Process()
   3:开启进程  进程对象.start()
multiprocessing.Process() 
  介绍一下 进程对象创建时的参数列表  关键字传参方式
    target = 执行的任务 函数名  
    name = 给子进程设置名字
   还有两个参数 是服务于 任务函数的传参
    args  以元组形式 将参数传递到 子任务函数上
    kwargs 以字典形式 将参数传递  子任务函数上

"""
import multiprocessing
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


if __name__ == '__main__':  # 开启一个主进程！！！
    # 调用函数  主进程中调用函数 --- 只有一个进程 这个单进程程序(单任务程序)
    # 创建一个子进程 执行吃任务的  参数target 当前进程要执行的目标任务
    # args=(1,10)元组形式将参数传递到子任务上了
    p1 = multiprocessing.Process(target=eat, args=(1, 10))
    # 创建一个子进程 执行学习的          # kwargs
    p2 = multiprocessing.Process(target=study, kwargs={'b': 10})

    # 启动吃进程
    p1.start()
    # 启动学进程
    p2.start()