"""
 pymysql入门
   先导入了数据库信息
"""
"""
  PyMysql操作六步 
    1:导入模块  import pymysql
    2:建立连接  conn = pymysql.connect(host, user, password, db, port)
    3:创建游标  cursor = conn.cursor()
    4:执行SQL  cursor.execute(sql)
      获取结果  results = cursor.fetchall() 获取全部结果 
               result = cursor.fetchone() 获取一条结果
    5:关闭游标  cursor.close()
    6:关闭连接  conn.close()
"""
# 1 导入模块
import pymysql
# 2 建立连接
conn = pymysql.connect(
    host='localhost',# 主机地址 如果本地 localhost 或者 127.0.0.1
    user='root', # 数据库用户名
    password='123456', # 数据库密码
    db='jing_dong', # 数据库名
    port=3306, # 端口号
    charset='utf8' # 编码集
)
# 3 创建游标
cursor = conn.cursor()
# 4 执行SQL
sql = 'select * from goods'
row = cursor.execute(sql)
print(f'查询到了{row}行数据--row影响的行数')
# 获取结果
# fetchone 一次一次的拿去一条数据  每一行数据是元组
data1 = cursor.fetchone()
print(f'第一行数据--{data1}')
data2 = cursor.fetchone()
print(f'第二行数据--{data2}')
# fetchall 一次拿去所有数据     #整体是一个包含多个元组的 元组
dataAll = cursor.fetchall()
print(f'fetchall查到的数据{dataAll},type(dataAll):{type(dataAll)}')

# 5 关闭游标
cursor.close()
# 6 关闭连接
conn.close()



