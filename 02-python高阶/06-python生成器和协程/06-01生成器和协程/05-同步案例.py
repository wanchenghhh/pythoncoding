import time


def download(name): # 下载电影
    print(f'开始下载:{name}')
    time.sleep(1)#模拟 对外等待时间
    print(f'{name}下载完成')

# 同步玩法 按顺序 有需要等待 所有任务都等待
start = time.time()# 统计当前时间
# 三个任务
download("龙餐馆")
download("乡村老尸")
download("走马上任")

end  = time.time()

print(f'总耗时{end-start:.1f}秒')