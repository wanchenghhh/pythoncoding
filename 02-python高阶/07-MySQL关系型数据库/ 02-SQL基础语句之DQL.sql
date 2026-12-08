# 创建数据库: create database 库名;
CREATE DATABASE IF NOT EXISTS my_db CHARSET=utf8;

# 使用数据库: use 库名;
USE my_db;

# 创建表: create table 表名(字段名 字段类型 [约束],...);
# 建测试表
drop table if EXISTS products;
CREATE TABLE IF NOT EXISTS products
(
    id          INT PRIMARY KEY AUTO_INCREMENT, -- 商品ID
    name        VARCHAR(24)    NOT NULL,        -- 商品名称
    price       DECIMAL(10, 2) NOT NULL,        -- 商品价格
    score       DECIMAL(5, 2),                  -- 商品评分，可以为空
    is_self     VARCHAR(8),                     -- 是否自营
    category_id INT                             -- 商品类别ID
);

drop table if EXISTS category;
CREATE TABLE IF NOT EXISTS category
(
    id   INT PRIMARY KEY AUTO_INCREMENT, -- 商品类别ID
    name VARCHAR(24) NOT NULL            -- 类别名称
);

# 插入数据: insert into 表名 (字段名,字段名) values(字段值,字段值),(字段值,字段值);
# 添加测试数据
INSERT INTO category
VALUES (1, '手机'),
       (2, '电脑'),
       (3, '美妆'),
       (4, '家居');

INSERT INTO products
VALUES (1, '华为Mate50', 5499.00, 9.70, '自营', 1),
       (2, '荣耀80', 2399.00, 9.50, '自营', 1),
       (3, '荣耀80', 2199.00, 9.30, '非自营', 1),
       (4, '红米note 11', 999.00, 9.00, '非自营', 1),
       (5, '联想小新14', 4199.00, 9.20, '自营', 2),
       (6, '惠普战66', 4499.90, 9.30, '自营', 2),
       (7, '苹果Air13', 6198.00, 9.10, '非自营', 2),
       (8, '华为MateBook14', 5599.00, 9.30, '非自营', 2),
       (9, '兰蔻小黑瓶', 1100.00, 9.60, '自营', 3),
       (10, '雅诗兰黛粉底液', 920.00, 9.40, '自营', 3),
       (11, '阿玛尼红管405', 350.00, NULL, '非自营', 3),
       (12, '迪奥996', 330.00, 9.70, '非自营', 3);

/*
 基础查询
   select 查什么
   from 从哪查
 select [distinct] 字段名 / *  from 表名
 解释
    语法中看到 [] 表示可选
    字段名 需要查询展示的字段/列
    *   所有字段
   distinct 完成字段值的去重

   字段名 as 字段别名
   表名 as  表别名
   这个as 可以省略  注意 这个起别名只是在展示的时候 表里不会改变

 */
# 基础练习
-- 需求1: 查看所有商品
select * from products;
-- 需求2: 查看所有商品的名称和价格
select name, price from products;
-- 需求3: 查看所有商品的名称和价格,要求给字段名起别名展示
select name as 商品名称, price as 商品价格 from products;
-- 需求4: 查看所有商品的名称和价格,要求给表名起别名并使用
select name as 商品名称, price as 商品价格 from products as p;
# 什么时候表需要起别名呢 主要在 多表连接查询的时候
-- 如果给表起了表名,(多表下)必须用别名调用字段 as可以省略
select p.name  商品名称, p.price  商品价格 from products  p;
select name as 商品名称, price*0.1 as 骨折价 from products;
-- 需求5: 查看所有商品的分类编号,要求去重展示
select distinct category_id from products;


/*
   where 条件查询关键字
   语法: where 条件
     条件: 其实就是一个结果为真假的语句
       如果条件结果是真 就是我们要查询的内容
   select *|字段名 from 表名 where 条件
 */
# 比较运算符  = > >= < <=   <>  !=
-- 需求1: 查询所有'自营'的商品
select * from products where is_self = '自营';
-- 需求2: 查询评分在'9.50'(不含)以上的商品
select * from products where score > 9.50;
-- 需求3: 查询评分在'9.50'(含)以上的商品
select * from products where score >= 9.50;
-- 需求4: 查询价格在999(不含)以下的商品
select * from products where price < 999;
-- 需求5: 查询价格在999(含)以下的商品
select * from products where price <= 999;
-- 需求6: 查询评分不等于9.30的商品
select * from products where score <> 9.30;
select * from products where score != 9.30;


# 逻辑运算符   and 与 并且  or 或 或者  not 非 不是
-- 需求1: 查询自营商品中所有价格大于2000的商品信息
select * from products where is_self = '自营' and price > 2000;
-- 需求2: 查询商品评分在9.0(含)-9.5(含)之间的商品信息
select * from products where  score >= 9.0 and score <= 9.5 ;
-- 需求3: 查询商品价格在1000(含)到3000(含)之间的商品信息
select * from products where price >= 1000 and price <= 3000;
-- 需求4: 查询价格是999或者2199或者2399的商品
select * from products where price = 999 or price = 2199 or price = 2399;
-- 需求5: 查询商品是'华为Mate50'或者'荣耀80'的商品
select * from products where name = '华为Mate50' or name = '荣耀80';

-- 需求6: 查询商品不是自营的商品
select * from products where is_self != '自营';
select * from products where not is_self = '自营';
-- 需求7: 查询商品不在1000到3000之间的商品
select * from products where not (price >= 1000 and price <= 3000);

/*
  between...and....  表示一个连续范围的查询
和
  in  表示一个离散范围的查询  不连续的
      in (值1,值2,值3)  这几个值都行 底层逻辑 字段=值1 or 字段=值2 or 字段=值3

*/

-- 需求1: 查询商品价格在1000(含)到3000(含)之间的商品信息
select * from products where price between 1000 and 3000;
-- 注意: 以下语法是错误的
select * from products where 1000 <= price <=3000;
-- 需求2: 查询商品不在1000到3000之间的商品
select * from products where price not between 1000 and 3000;
-- 需求3: 查询价格是999或者2199或者2399的商品
select * from products where price in (999, 2199, 2399);
-- 需求4: 查询商品是'华为Mate50'或者'荣耀80'的商品
select * from products where name in('华为Mate50','荣耀80');


-- 关键字: like   符号 %:任意多个字符  _:任意1个字符

-- 需求1: 查询商品名称以'华'开头的商品信息
select * from products where name like '华%';
-- 需求2: 查询商品名称以'华'开头并且8个字符的商品信息
select * from products where name like '华_______';
-- 需求3: 查询商品名称以'66'结尾商品信息
select * from products where name like '%66';
-- 需求4: 查询商品名称中包含'兰'字的商品信息
select * from products where name like '%兰%';
-- 需求5: 查询商品名称中第3个字是'兰'字的商品信息
select * from products where name like '__兰%';

# IS NULL 是空的 不存在    IS NOT NULL 是不为空的
-- 需求1:查询未评分的商品信息
select * from products where score is null ;

-- 为了方便演示null和'','null'的区别,可以插入部分测试数据
-- 为了方便演示null和'','null'的区别,可以插入部分测试数据
insert into products(name,price) values('拯救者Y9000','15999');
insert into products(name,price) values('null','99');
insert into products(name,price) values('',0);

#  NULL/null 表示不存在  'null'值是null字符串  ''值是空字符串
-- 需求2:查询商品名称是'null'的商品信息
select * from products where name = 'null';
-- 需求3:查询商品名称是''的商品信息
select * from products where name = '';

