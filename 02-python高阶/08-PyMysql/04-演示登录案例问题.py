# 用户登录
username = input('请输入用户名:')
password = input('请输入密码:')
# 后台python代码连接数据库判断
# 1.导入pymysql模块
import pymysql
# 2.创建连接对象
conn = pymysql.connect(
    host='127.0.0.1',
    port=3306,
    user='root',
    password='123456',
    database='jing_dong'
)
# 3.创建游标对象
cur = conn.cursor()
# 4.执行sql语句(判断是否登录成功)
#  如果有人利用了语法漏洞  例如  输入  ' or '1'='1 之后 被sql语句解析成了 语法一部分
#                               or 当成了 语法 逻辑运算符了
#  这种被称为SQL注入！
row = cur.execute(f"select * from user where user='{username}' and pwd='{password}'")
if row:# row 影响行数  非0 就是True
    print('登录成功')
else: # False
    print('登录失败')
# 5.关闭游标
cur.close()
# 6.关闭连接
conn.close()