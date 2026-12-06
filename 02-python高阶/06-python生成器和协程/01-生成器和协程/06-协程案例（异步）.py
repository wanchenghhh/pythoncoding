import time, asyncio

"""
  协程 
    在同一个线程中,多个任务协同执行！！
    体现 异步操作 不让cpu闲着 

  怎么做 
   1:任务变成异步任务  async    
   2: 等待用 await  asyncio.sleep(1)支持异步的等待 
   3: asyncio.run(任务编排)
"""


# 异步任务函数
async def download(name):  # 下载电影
    print(f'开始下载:{name}')
    await asyncio.sleep(1)  # 异步等待 其实底层 yield 这里让出去 你找别的任务执行 一秒之后再来继续执行
    print(f'{name}下载完成')


#  任务编排函数
async def task_main():
    # 定义三个任务
    task1 = asyncio.create_task(download("灌篮高手"))
    task2 = asyncio.create_task(download("喜羊羊和灰太狼"))
    task3 = asyncio.create_task(download("葫芦娃"))

    await task1
    await task2
    await task3


# 同步玩法 按顺序 有需要等待 所有任务都等待
start = time.time()  # 统计当前时间

asyncio.run(task_main())

end = time.time()

print(f'总耗时{end - start:.1f}秒')