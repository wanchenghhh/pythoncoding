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

# 值是Sort Set结构 操作  适合存列表
"""
   zset也是一个set 说明元素是去重的！！ 
     底层元素存储的时候需要带一个 数值~~ 数值是用来决定元素的顺序的 
     所以这种集合叫 有序集合
"""
# 添加 zadd(键,{元素:分数,元素:分数....})
r.zadd('sgqyz',{
    '吕布':999,
    '赵云':798,
    '关羽':888,
    '张飞':648,
    '刘备':38
})
# 按照分数 升序获取 zrange(键,0,-1)
asc_players = r.zrange('sgqyz',0,-1)
print(f'升序排名:{asc_players}')
asc_players2 = r.zrange('sgqyz',0,-1,withscores=True)
print(f'升序排名带分~:{asc_players2}')
# 按照分数降序
desc_players = r.zrevrange('sgqyz',0,-1,withscores=True)
print(f'降序排名带分~:{desc_players}')

# 获取指定元素的分数
score = r.zscore('sgqyz','关羽')
print(f'关羽的分数:{score}')

# 刘备充值
r.zincrby('sgqyz',648,'刘备')
desc_players2 = r.zrevrange('sgqyz',0,-1,withscores=True)
print(f'降序排名带分~:{desc_players2}')

# rank 排名 从0开始
print(f'刘备的升序排名:{r.zrank('sgqyz','刘备')}')
print(f'刘备的降序排名:{r.zrevrank('sgqyz','刘备')}')

# 刘备 不是从官方充值 封号
r.zrem('sgqyz','刘备')



