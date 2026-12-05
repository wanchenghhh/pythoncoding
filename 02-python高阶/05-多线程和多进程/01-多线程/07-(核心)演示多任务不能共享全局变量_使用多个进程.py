"""
  在多任务处理中
    使用多进程的方式,是无法完成共享全局变量的
  为什么呢？
    创建子进程的时候 其实底层是对主进程资源进行了拷贝！！
    也就是说子进程是主进程的一个副本！！！(深拷贝！)
    好比  双胞胎

"""
import multiprocessing
import os
# 定义全局变量
my_list = []

# 定义任务1 写的操作 往全局变量中添加 小豆 小晨  小宇
def write_data():
    print(f'当前进程id:{os.getpid()}')
    my_list.append('小豆')
    my_list.append('小晨')
    my_list.append('小宇')
    print(f'write访问全局变量:{my_list}')

# 任务2 直接读取
def read_data():
    print(f'当前进程id:{os.getpid()}')
    print(f'read访问全局变量:{my_list}')

if __name__ == '__main__':
    print(f'当前进程id:{os.getpid()}')
    # 依次创建两个进程 一个执行写 一个执行读
    p1 = multiprocessing.Process(target=write_data)
    p2 = multiprocessing.Process(target=read_data)
    # 启动
    p1.start()
    p2.start()
