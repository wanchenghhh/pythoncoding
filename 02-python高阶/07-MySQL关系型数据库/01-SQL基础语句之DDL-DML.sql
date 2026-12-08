/*
 1 SQL简介
     SQL 是结构化查询语言（Structured Query Language）的缩写，用于与数据库进行交互。
     通用性语句，用于操作数据库。

 2 SQL分类
     DDL 语句 -- 数据定义语言   定义数据库和表结构
     DML 语句 -- 数据操作语言   完成对表中数据的增删改
     DQL 语句 -- 数据查询语言   查询表中的数据的差
     DCL 语句 -- 数据控制语言   控制数据库的访问权限

 3 SQL语法
    sql语句可以单行书写,也可以多行书写,要以分号结尾！
    可以使用空格或者缩进来表达语句的可读性
    mysql语法是不区分大小写的，ctrl+shift+u 实现大小写切换
    注释  # -- 单行注释    多行注释 杠*开头  *杠结尾

 4 如何连接mysql
   mysql -hip地址 -P端口号  -u用户名 -p密码
   mysql -h127.0.0.1 -P3306 -uroot -p*****


 */
# DDL 创建库的语法
# 查看有那些数据库
SHOW DATABASES;
# 创建数据库
CREATE DATABASE test1;
# 查看数据库
SHOW DATABASES;
# 如果我们不知道数据库有没有存在 如果有就用之前的 如果没有就创建
CREATE DATABASE IF NOT EXISTS test1;
# 查看当前正在使用的数据库
SELECT DATABASE();
# 选择数据库  切换数据库
USE test1;
# 删除数据库
DROP DATABASE test1;

/*
 6 数据类型
  字符串类型
        varchar(长度)  可变长度字符串  varchar(20) 最长20 申请空间 有多少字符占多少空间,最大是20
        char(长度)     固定长度字符串  char(20) 最长20    申请空间 不管多少个都占20空间
       varchar 适合存变长数据  用户名 密码
       char 适合存固定长度数据  手机号 身份证号
  整数类型
     tinyint  int  bigint
  浮点类型
     float  double decimal
  日期类型
     date  time  datetime  year
     date  时间类型  yyyy-MM-dd
     time  时间类型  hh:mm:ss
     datetime  时间类型  yyyy-MM-dd hh:mm:ss
     year  年份类型  yyyy

 7 数据约束
       主键约束 primary key
                特点: 唯一  不能重复  非空 不能为空
                  一个表只有一个主键
                 如果主键是int类型,可以使用 自动增长的语法 实现主键的自增
                 自动增长的语法: auto_increment
       唯一约束 unique
              特点: 唯一  不能重复  可以为空
       默认约束 default
              特点: 字段不给值 会有默认值
       not null  不为空
              特点：字段不能为空
       外键约束: foreign key
            针对的是多表！！ 限制父表和子表字段的！！

 实操
  1:创建表
 create table 表名(
     字段1 类型 约束,
     字段2 类型 约束,
     字段3 类型 约束
 );
  2:DML语句 -- 数据操作语言

  3:DQL语句 -- 数据查询语言

 */

# 创建表
create database  test01;
use test01;
# 在库里面创建一个表
create table student(
    id  int unsigned primary key auto_increment comment '主键自增, 无符号整数',
    username varchar(20) unique not null comment '用户名, 最长20个字符,非空唯一',
    name varchar(20) not null comment '姓名, 最长20个字符, 不能为空',
    age int default 0 comment '默认年龄',
    height float comment '身高',
    birthday date
);
# 当前库里面有几张表
show tables;
# 查看表结构
desc student;


# 准备一个商品分类表 category 里面三个字段 id cname description
create table category(
    id int unsigned primary key auto_increment comment '主键自增, 无符号整数',
    cname varchar(20) unique not null comment '分类名, 最长20个字符,非空唯一',
    description varchar(255) comment '描述'
);
# 查看表结构
desc category;

# 往表中插入数据
# insert into 表名  (字段1,字段2....) values (值1,值2....)  往指定字段上插入值
insert into category (cname, description) values ('电子产品', '这是电子产品分类');
insert into category (id, cname) values (2, '服饰');
#  没有给插入值的字段 给null值
#  insert into 表名  values (值1,值2....)    注意事项 给值的顺序要和表中定义顺序一致
insert into category values (null, '食品', '这是食品分类');
                          # id给null值 其实是让它用自增的值
# 批量添加  在前面语法基础上 加 ,(),()
insert into category values
                         (null, '生活用品', '这是生活用品'),
                         (null, '图书', '这是图书分类');


# 实现表中数据的更新
# update 表名 set 字段1=值1,字段2=值2.... where 条件
update category set cname='家电' ;  # 慎用
update category set description='这是服饰分类' where id=2;

# 实现表中数据的删除
# 语法： delete from 表名 where 条件
delete from category where id=3;

# 查询
select * from category;
select cname,description from category;

select * from category where id=2;


