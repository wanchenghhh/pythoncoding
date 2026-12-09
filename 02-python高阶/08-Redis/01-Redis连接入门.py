"""
  使用python中 redis模块连接redis数据库
"""
"""

"""
# 1 导包
import redis
# 2 创建连接对象
r = redis.Redis(
    host='localhost',# 主机地址
    port=6379,# 端口号
    db=2,# 数据库编号
    password=None,# 密码
    decode_responses=True,# 是否自动将返回值中的字节数据转换为字符串
    protocol=2# 协议版本 提高兼容性！
)
# 3 测试连接
try:
    response = r.ping()
    print('连接成功', response)
except Exception as e:
    print('连接失败', e)
