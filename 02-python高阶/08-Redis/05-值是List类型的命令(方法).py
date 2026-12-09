# 1 导包
import redis
import time
# 2 创建连接对象
r = redis.Redis(
    host='localhost',# 主机地址
    port=6379,# 端口号
    db=2,# 数据库编号
    password=None,# 密码
    decode_responses=True,# 是否自动将返回值中的字节数据转换为字符串
    protocol=2# 协议版本 提高兼容性！
)

# 值是List结构 操作  适合存列表
"""
    lpush(键, 值1, 值2, ...) # 向列表左侧推送数据
    rpush(键, 值1, 值2, ...) # 向列表右侧推送数据
    lpop(键) # 从列表左侧弹出数据
    rpop(键) # 从列表右侧弹出数据
    lrange(键, 起始索引, 结束索引) # 获取列表指定范围的数据
"""
# 从左将元素推入到 列表中
r.lpush("tasklist", "task1", "task2", "task3")
# 从右将元素推入到 列表中
r.rpush("tasklist", "task4", "task5", "task6")

# 获取列表长度
len = r.llen("tasklist")
print(f'tasklist列表长度 :{len}') # 6

# 获取列表中指定范围的数据
all_list = r.lrange("tasklist", 0, -1)
print(f'查看任务队列 :{all_list}')
# 只是查看 前三个任务
first_three = r.lrange('tasklist', 0, 2)
print(f'先执行列表中前三个任务 :{first_three}')

#  拿出任务去执行 弹出任务！！
left_task = r.lpop('tasklist')# 从列表左侧弹出数据 task3
print(f'左侧弹出第一个元素:{left_task}')
right_task = r.rpop('tasklist')# 从列表右侧弹出数据 task6
print(f'右侧弹出第一个元素:{right_task}')

# 还剩多少个任务
print(f'剩余任务队列 :{r.lrange("tasklist", 0, -1)}')


