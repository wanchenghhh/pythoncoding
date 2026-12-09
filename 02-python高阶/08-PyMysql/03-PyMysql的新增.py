"""
完成新增  insert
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
# 1 导入模块中的connect方法
from pymysql import connect

# 2 建立连接
conn = connect(
    host='localhost',  # 主机地址 如果本地 localhost 或者 127.0.0.1
    user='root',  # 数据库用户名
    password='123456',  # 数据库密码
    db='jing_dong',  # 数据库名
    port=3306,  # 端口号
    charset='utf8'  # 编码集
)
# 3 创建游标
cursor = conn.cursor()
# 4 执行SQL
sql = "insert into goods(name,cate_name,brand_name,price) values (%s,%s,%s,%s)"
row = cursor.execute(sql, ('测试2', '测试2', '测试2', 2000))
print(f'插入了{row}行数据--row影响的行数')
# pymysql 是手动事务提交的！！
conn.commit()

# 5 关闭游标
cursor.close()
# 6 关闭连接
conn.close()



