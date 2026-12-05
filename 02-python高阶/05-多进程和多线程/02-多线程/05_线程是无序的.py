"""
  进程是无序的
"""
import threading
import time

def show():
    time.sleep(0.2)
    print(f"当前子线程程名字:{threading.current_thread().name}")

if __name__ == '__main__':
    # 创建线程对象
    for i in range(6):
        p=threading.Thread(target=show)
        # 开启进程
        p.start()