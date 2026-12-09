# 1 导包
import redis
import time

# 2 创建连接对象
r = redis.Redis(
    host='localhost',  # 主机地址
    port=6379,  # 端口号
    db=2,  # 数据库编号
    password=None,  # 密码
    decode_responses=True,  # 是否自动将返回值中的字节数据转换为字符串
    protocol=2  # 协议版本 提高兼容性！
)
"""
   实现抖音视频点赞效果

"""
# 设置一个点赞数
r.set('good', '0')  # 设置一个点赞数 0
print(f'小龙龙发布了一个跳舞搞笑的视频，当前点赞数为：{r.get("good")}')

# 发到班级群
r.incr('good')  # 点赞数加1
r.incr('good')  # 点赞数加1
r.incr('good')  # 点赞数加1
r.incr('good')  # 点赞数加1
r.incr('good')  # 点赞数加1
print(f'同学点赞之后，当前点赞数为：{r.get("good")}')

# 投 抖＋
r.incrby('good', 1000)
print(f'小龙龙投了抖加之后，当前点赞数为：{r.get("good")}')

# 取消点赞
r.decr('good')
r.decr('good')
print(f'取消2个点赞之后，当前点赞数为：{r.get("good")}')
# 削减点赞数
r.decrby('good', 500)
print(f'削减500个点赞之后，当前点赞数为：{r.get("good")}')

r.close()

