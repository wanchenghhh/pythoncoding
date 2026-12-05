"""
  演示 主线程和子线程的结束顺序
  默认情况下
    子线程并没有随着主线程的代码的结束而结束
  如果想实现
    主线程代码执行完毕 子线程要结束
    子线程设置为守护线程
      两种设置方式
        方式一 在 threading.Thread(daemon=True)
        方式二  线程对象.setDaemon(True)过时了 用新的
                线程对象.daemon = True
"""
import threading
import time
import multiprocessing

# 1;定义一个任务 作子线程
def stu_study():
    for i in range(1,11):
        print(f'子线程正在学习第{i}单词~~~')
        time.sleep(0.1)
    print(f'子线程所有代码都执行完毕,子线程结束了')

# 主进程
if __name__ == '__main__':
    print(f'主线程开始.....')

      # 创建子线程  快多了！！！
    #t1 = threading.Thread(target=stu_study,daemon=True) 设置为守护线程
    t1 = threading.Thread(target=stu_study)

    #t1.setDaemon(True)
    t1.daemon = True

    t1.start()


    print(f'主线程代码结束.....')