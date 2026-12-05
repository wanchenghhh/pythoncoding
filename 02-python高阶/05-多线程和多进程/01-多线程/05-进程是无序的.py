"""
  进程是无序的
"""
import multiprocessing
import time

def show():
    time.sleep(0.2)
    print(f"当前子进程名字:{multiprocessing.current_process().name}")

if __name__ == '__main__':
    # 创建进程对象
    for i in range(6):
        p=multiprocessing.Process(target=show)
        # 开启进程
        p.start()