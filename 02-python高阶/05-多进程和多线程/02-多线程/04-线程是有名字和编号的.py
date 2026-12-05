"""

"""
"""
  研究每个线程的名字 以及 线程的编号 
    获取 执行当前代码的线程对象 threading.current_thread().name
    通过现象观察发现:
       主线程 叫 MainThread
       子线程  Thread-序号(任务函数名)
  研究线程的编号 
     ident       属于Python内部给线程的 "内部员工号"  对python解释器
     native_id   理解为是操作系统给线程发的"身份证号",可以被系统中的工具追踪~  
"""

import threading
import time
# 定义函数
def eat():
    #print(f'执行eat任务的的进程pid是:{os.getpid()}')
    print(f'子线程的名字:{threading.current_thread().name}')
    print(f'子线程的内部id:{threading.current_thread().ident}')
    print(f'子线程的系统id:{threading.current_thread().native_id}')
    for i in range(1,6):
        print(f'正在吃第{i}个饼干！')
        time.sleep(0.1) # 设置一个耗时

def study():
    #print(f'执行study任务的的进程pid是:{os.getpid()}')
    print(f'子线程的名字:{threading.current_thread().name}')
    print(f'子线程的内部id:{threading.current_thread().ident}')
    print(f'子线程的系统id:{threading.current_thread().native_id}')
    for i in range(1,6):
        print(f'正在背第{i}个单词！！')
        time.sleep(0.1) # 背一个单词的时间

if __name__ == '__main__': # 开启一个主进程！！！
   # print(f'执行mian的的进程pid是:{os.getpid()}')
    # 默认是主线程
    print(f'主线程的名字:{threading.current_thread().name}')
    print(f'主线程的内部id:{threading.current_thread().ident}')
    print(f'主线程的系统id:{threading.current_thread().native_id}')
    # 创建一个子线程 执行吃任务的  参数使用关键字传参target 当前线程要执行的目标任务
    t1 = threading.Thread(target=eat,name='吃货')
    # 创建一个子进程 执行学习的
    t2 = threading.Thread(target=study,name='学霸')

    # 启动吃线程
    t1.start()
    # 启动学线程
    t2.start()