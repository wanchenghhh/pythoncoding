"""
  演示 主进程和子进程的结束顺序
  默认情况下 子进程并没有随着主进程的结束而结束
  微信里面是 主进程结束 子进程也结束！！

  有两种方式
    第一种设置守护进程 ！！！
       在子进程开启之前
       子进程对象.daemon = True
       这样的话 主进程关闭之后子进程立刻关闭 不再执行任何代码
    第二种方式 在开启子进程之后    在主进程正常结束 进行强制终止
        p.terminate()
"""
import time
import multiprocessing

# 1;定义一个任务 作为子进程执行的任务
def stu_study():
    for i in range(1,11):
        print(f'子进程正在学习第{i}单词~~~')
        time.sleep(0.1)
    print(f'子进程所有代码都执行完毕,子进程结束了')

# 主进程
if __name__ == '__main__':
    print(f'主进程开始.....')

    # 创建子进程  进程的创建时间是非常长的 ！在老师电脑上形成一个新的进程需要1.9秒！
    p = multiprocessing.Process(target=stu_study)
    # 在子进程开启之前 设置为 守护进程
    p.daemon = True
    # 开启子进程
    p.start()

    time.sleep(2.5) # 让子进程产生 并运行代码 看好的效果 不然 主进程嘎的太快的
    print(f'主进程结束.....')
   #  p.terminate()# 主进程结束 子进程自己停掉