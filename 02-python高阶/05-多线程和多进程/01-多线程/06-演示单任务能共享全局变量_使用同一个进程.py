"""
  在单任务处理中
    使用进程的方式 是可以共享全局变量的

"""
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
    # 依次调用任务
    write_data()
    read_data()