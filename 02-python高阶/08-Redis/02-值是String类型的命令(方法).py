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
   值是字符串形式
     set(键,值) 设置指定的键和值
     get(键)  获取指定的键的值
     mset({键1:值1,键2:值2,键3:值3....}) 设置多个键值对数据
     mget([键1,键2,键3....]) 获取多个键的值

"""
r.set('name', '李易峰')  # 设置指定的键和值
print(r.get('name'))  # 获取指定的键的值
# 批量设置和获取
r.mset({'name1': '肖战', 'name2': '王一博', 'name3': '王二博'})
print(r.mget(['name1', 'name2', 'name3']))

# 设置值的时候设置超时时间
r.set('code', '9527', ex=3)
print(r.get('code'))
time.sleep(4)
print(r.get('code'))

