"""
  在多任务处理中
    使用多线程的方式 可以共享全局变量
  为什么呢？
   因为 进程时cpu最小资源分配单位
     而我们的 线程 1104  2664 18620
     它们在同一个进程中  就共享这个进程中的资源！！

"""
import threading
# 定义全局变量
my_list = []

# 定义任务1 写的操作 往全局变量中添加 小豆 小晨  小宇
def write_data():
    print(f'当前线程id:{threading.current_thread().ident}')
    my_list.append('小豆')
    my_list.append('小晨')
    my_list.append('小宇')
    print(f'write访问全局变量:{my_list}')

# 任务2 直接读取
def read_data():
    print(f'当前线程id:{threading.current_thread().ident}')
    print(f'read访问全局变量:{my_list}')

if __name__ == '__main__':
    print(f'当前线程id:{threading.current_thread().ident}')
    # 依次创建两个进程 一个执行写 一个执行读
    t1 = threading.Thread(target=write_data)
    t2 = threading.Thread(target=read_data)
    # 启动
    t1.start()
    t2.start()
    t1.join()  # 在这里指的是的 t1线程执行完毕之后  main线程再继续
    t2.join()  # 这里指的是 t2线程执行完毕后  main线程再执行
    print('主线程结束')
