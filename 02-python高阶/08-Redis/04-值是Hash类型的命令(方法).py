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
值是Hash结构 操作  适合存对象
  hset(键, 字段,值)
  键还是字符串类型  值(字典)--是多对儿键值对
"""
# 存数据
r.hset("stu:1001", "name", "zhangsan")
r.hset("stu:1001", "age", "18")
r.hset("stu:1001", "city", "长春")
# 取单个属性数据
name = r.hget("stu:1001", "name")
print(f'stu:1001对象的name属性 :{name}') # zhangsan

# 取stu:1001 对象中所有数据
stu_info = r.hgetall("stu:1001")  #返回字典
print(f'stu:1001对象的所有数据 :{stu_info}') # {'name': 'zhangsan', 'age': '18', 'city': '长春'}
# 批量存
r.hmset("stu:1002", {"name": "李四", "age": "36", "city": "东莞"})
# 获取指定 对象里面的指定属性
stu2_fields = r.hmget('stu:1002', ['name', 'city']) #列表
print(f'stu:1002对象的name和city属性 :{stu2_fields}')# ['李四', '东莞']

# 获取对象中所有属性值
fields_values = r.hvals("stu:1002")
print(f'stu:1002对象的所有属性值 :{fields_values}') # stu:1002对象的所有属性值 :['李四', '36', '东莞']
# 删除指定数据 找到 外层的键 属性名
r.hdel("stu:1002", "age")

print(f'stu:1002对象删除age属性之后 :{r.hgetall("stu:1002")}')



r.close()

