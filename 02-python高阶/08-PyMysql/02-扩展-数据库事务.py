"""
 扩展 数据库事务
"""
"""
注意数据库的引擎必须支持事务！默认InnoDB支持，MyISAM不支持！
准备演示数据
    use jing_dong;
    create table account(
        id int primary key auto_increment comment '主键,自动增长',
        name varchar(20) not null comment '账户名称',
        money decimal(6,2) not null comment '账户余额'
    );
    insert into account(name, money)
                  VALUES ('永庆大帝',1000),('杰哥不要',1000);

什么是事务   transaction   事务
    事务是一组SQL语句，这些SQL语句要么全部执行成功，要么全部不执行。
    俗话: 是一组原子性的sql操作,要么全部成功,要么全部失败.
       成功--提交数据,数据发生永久改变。    commit
       失败--回滚数据,数据恢复到之前的状态。 rollback
    经典场景:
       转账操作: 
          永庆大帝 给 杰哥不要  转 100
          两个操作--两条sql语句   应该具备原子性！   
              永庆大帝 减 100
              杰哥不要 增 100
          永庆大帝 -100 服务器宕机了 杰哥不要 没有加100 应该回滚
          永庆大帝 -100  杰哥不要 +100  应该提交 
    在mysql中 事务默认是自动提交的！一个sql就是一个事务！
        update account set money = money-100 where name = '永庆大帝'; 
        当我执行完上面这个sql，就会完成自动提交！！
    所以转账用默认事务控制是不合适的！！ 
    因为我们想 减钱 加钱 它们看作一个整体,也就是两个sql当成一个事务看待！！
    所以需要进行手动控制事务！！
    手动控制事务:
      目的 保证多条sql操作是一个整体！
      步骤
         1. 开启事务  begin;
         2. 执行sql  
         3. 提交事务或者回滚事务  如果代码没有问题就commit 如果代码有问题就rollback回滚！
      因为事务具备隔离性！ 多个事务并发相互之间不会受影响！
      必须引擎支持事务！默认InnoDB支持，MyISAM不支持！

      事务具有四大特性:ACID
       1. 原子性: 一个事务中的所有操作要么全部成功，要么全部失败！
       2. 一致性: 事务执行前后，数据从一个一致性状态转变为另一个一致性状态！(前后总金额不变)
       3. 隔离性: 事务在执行过程中，相互之间不会干扰！
       4. 持久性: 事务一旦提交，修改是永久性的！即使服务器宕机也不会影响数据！
      转账！ 减钱加钱
      下单减库存！ 下单 生成一个订单！同时减库存！
    在pymysql中有 控制语法 
     通过连接对象控制事务     
"""
# 1 导入模块
import pymysql

# 2 建立连接
conn = pymysql.connect(
    host='localhost',  # 主机地址 如果本地 localhost 或者 127.0.0.1
    user='root',  # 数据库用户名
    password='123456',  # 数据库密码
    db='jing_dong',  # 数据库名
    port=3306,  # 端口号
    charset='utf8'  # 编码集
)
# 3 创建游标
cursor = conn.cursor()
# 4 开启事务
conn.begin()

try:  # 检视这段代码 会不会发生异常
    cursor.execute("update account set money = money-100 where name = '永庆大帝'");
    cursor.execute("update account set money = money+100 where name = '杰哥不要'");
    conn.commit()  # 提交
    print(f'转账成功')
except Exception as e:  # 捕获异常 代码遇到问题了！！
    print(f'转账失败{e}')
    conn.rollback()  # 回滚
finally:  # 无论是否发生异常都会执行
    cursor.close()
    conn.close()
