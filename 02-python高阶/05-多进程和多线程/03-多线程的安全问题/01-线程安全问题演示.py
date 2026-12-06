"""
 实现一个案例:
    A B 两个线程 共同完成 从 0 数到 100
    任务一样
 实现
    创建一个数数函数
    在 main线程中 创建AB两个线程 启动 数数 看效果
    现在
      出现重复的数据了  数据的安全没法保证
    当前是多线程程序  共享一个数据   修改

"""
import threading
import time

# 计数器的值
count = 0
# 目标值
target = 100

# 数数函数
def count_work():
    global count
    while True: # 没数到目标 继续
        if count >= target:
            break
        # 计数器累加
        count += 1   #  temp = count+1  count = temp
        time.sleep(0.01)
        print(f'当前{threading.current_thread().name}线程数到:{count}  ')



if __name__ == '__main__':
    # 创建两个线程 A B
    t1 = threading.Thread(target=count_work,name='A')
    t2 = threading.Thread(target=count_work,name='B')
    # 启动
    t1.start()
    t2.start()

    t1.join() #t1做完
    t2.join() #t2做完
    print(f'最终count:{count}')