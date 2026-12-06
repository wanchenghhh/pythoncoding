"""
 互斥锁解决线程安全问题
   创建一个互斥锁对象
       threading.Lock()
   在有共享资源操作的地方加锁  lock.acquire()
   在操作完成之后 一定要释放锁 否则就卡着！！lock.release()

   需要注意我们的判断条件！！加锁之后 一般判断条件写里面 ！

"""
import threading
import time

# 计数器的值
count = 0
# 目标值
target = 100

# 定义一个互斥锁对象
lock = threading.Lock()

# 数数函数
def count_work():
    global count
    while True: #  不知道次数
        lock.acquire()  #每次操作 只有一个线程
        if count >= target:  # 判断循环结束条件
            lock.release()  # 释放锁
            break
        # 计数器累加
        count += 1   #  temp = count+1  count = temp
        time.sleep(0.01)
        print(f'当前{threading.current_thread().name}线程数到:{count}  ')
        lock.release() # 释放锁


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
