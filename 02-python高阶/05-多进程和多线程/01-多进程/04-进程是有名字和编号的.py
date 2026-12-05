"""
  进程的名字和编号
    进程的名字 系统可以给默认的名字
    也可以自己去设置
    系统默认 给主进程起的名字是 MainProcess
           给子进程起的名字 按顺序从1开始   Process-1 Process-2....
    可以自定义吗？
"""
"""
 抛砖引玉！！
   每个进程都是由cpu资源调度构建出来的,操作系统中实际上是由操作系统层面来完成的。
   操作系统在构建进程的时候，为了方便管理,给每一个进程都设置了编号！
   编号在当前环境中是唯一的！！
   所以在程序中我们只能获取 ！
   引入包 import os
       getpid = os.getpid() 获取进程id  
       ppid = os.getppid() 获取该进程的父进程id
"""
import os
import multiprocessing
import time
# 定义函数
def eat():
    print(f'执行eat任务的的子进程名字是:{multiprocessing.current_process().name}')
    print(f'执行eat任务的的子进程pid是:{os.getpid()},父id:{os.getppid()}')
    for i in range(1,6):
        print(f'正在吃第{i}个饼干！')
        time.sleep(0.1) # 设置一个耗时

def study():
    print(f'执行study任务的的子进程名字是:{multiprocessing.current_process().name}')
    print(f'执行study任务的的子进程pid是:{os.getpid()},父id:{os.getppid()}')
    for i in range(1,6):
        print(f'正在背第{i}个单词！！')
        time.sleep(0.1) # 背一个单词的时间

if __name__ == '__main__': # 开启一个主进程！！！
    # 获取  正在执行  当前这段代码的 进程名字
    #  multiprocessing.current_process() 获取当前进程
    #  multiprocessing.current_process().name 获取当前进程
    print(f'主进程的默认名字是:{multiprocessing.current_process().name }')
    print(f'主进程的id:{os.getpid()}')
    print(f'主进程的父id:{os.getppid()}') #有值 因为 在pycharm里面启动的
    # 调用函数  主进程中调用函数 --- 只有一个进程 这个单进程程序(单任务程序)
    # 创建一个子进程 执行吃任务的  参数使用关键字传参target 当前进程要执行的目标任务
    p1 = multiprocessing.Process(target=eat,name='小p1')
    # 创建一个子进程 执行学习的
    p2 = multiprocessing.Process(target=study,name='小p2')

    # 启动吃进程
    p1.start()
    # 启动学进程
    p2.start()