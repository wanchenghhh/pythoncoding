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

# 值是Set结构 操作  适合存列表
"""
   set可以实现去重 无序  集合结构
       sadd(键, 值1, 值2, ...) # 向集合中添加数据
       smembers(键) # 获取集合中所有数据
       scard(键) # 获取集合中数据个数
       srem(键, 值) # 从集合中删除数据
"""
# 准备存储 学科数据！！集合存储  去重 无序
r.sadd("subjects", "java", "python", "c++", "c##", "python", "java", "go", "php")
# 获取集合中所有数据
subjects = r.smembers("subjects")
print(f'所有学科 :{subjects}')# 完成了去重
# 获取集合个数
print(f'集合个数 :{r.scard("subjects")}')
# 从集合中删除数据
r.srem("subjects", "python")
print(f'集合中还有python吗? :{r.sismember("subjects", "python")}')
print(f'删除python之后 :{r.smembers("subjects")}')

print('='*30)

r.sadd("set1", "a", "b", "c", "d")
r.sadd("set2", "c", "d", "e", "f")
print(f'set1和set2的交集 :{r.sinter("set1", "set2")}') # c d
print(f'set1和set2的并集 :{r.sunion("set1", "set2")}')# a b c d e f
print(f'set1和set2的差集 :{r.sdiff("set1", "set2")}')# a b
print(f'set2和set1的差集 :{r.sdiff("set2", "set1")}')# e f




