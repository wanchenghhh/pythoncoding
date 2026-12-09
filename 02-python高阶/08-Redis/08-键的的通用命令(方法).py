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


"""
  键的通用命令操作  
"""
# 检查键是否存在
print(f'name4存在吗?{r.exists('name4')}')# 0
print(f'name3存在吗?{r.exists('name3')}')# 1
# name3设置过期时间
r.expire('name3',60)# 一分钟
time.sleep(3)
ttl = r.ttl('name3')
print(f'name3的剩余时间:{ttl}')

# 查看所有的键 keys *
keys = r.keys("*")
print(f'keys:{keys}')

# stu开头 keys stu*\
print(f'stu开头的键:{r.keys("stu*")}')

# 删除键 del 键
r.delete('name')

# 查看类型
print(f'sgqyz的类型：{r.type("sgqyz")}')





