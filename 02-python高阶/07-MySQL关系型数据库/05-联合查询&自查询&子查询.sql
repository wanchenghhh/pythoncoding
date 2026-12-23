/*
 联合查询
   union: 联合查询，多个查询结果合并成一个结果集，自动去重
   union all: 联合查询，多个查询结果合并成一个结果集，不去重
 注意: 1. 联合查询的多个查询条件，查询列数必须相同
      2. 联合查询的多个查询条件，查询列类型必须兼容

 历史订单信息
    三个月内订单表 orders
    三个月到半年订单表 orders_6m
    半年以上订单表 orders_1y

   查询 一年内的订单信息
       select * from orders
       union
       select * from orders_6m
       union
       select * from orders_1y;

 */
# 先选库
use my_db;
select name,price from products where category_id=1
union
select name,price from products where is_self='自营' ;

select name,price from products where category_id=1
union all
select name,price from products where is_self='自营' ;

/*
  自关联查询 也叫自查询 self join
  自己关联自己，即一个表和自己进行连接查询
*/
#  省市区  表名 areas
select id,title,pid from areas where title='福建省';
# 查看 山东省 下所有的城市！
/*
  areas 表
     省份表
     城市表
     区域表
  我们把这张表 当做 三张表看待
  省份表  省份id  省份title  省份pid
  城市表  城市id  城市title  城市pid
 */
select
  sheng.title 省份名称,
  city.title 城市名称
from
    areas sheng
join
    areas city on sheng.id=city.pid
where
    sheng.title='山东省';
# 邯郸市 下所有的区县
select
  city.title 城市名称,
  area.title 区县名称
from
    areas city
join
    areas area on city.id=area.pid
where
    city.title='邯郸市';

# 山西省 下所有的城市  以及 所有 区县
select
  sheng.title 省份名称,
  city.title 城市名称,
  area.title 区县名称
from
    areas sheng
join
    areas city on sheng.id=city.pid
join
    areas area on city.id=area.pid
where
    sheng.title='山西省';

/*
 自关联应用场景
  员工表
    id  员工id
    name  员工名称
    age   员工年龄
    sex   员工性别
    manager_id 员工上司id
 */

 /*
   查询出 商品表中 价格最高的商品信息
   使用两条sql完成
  */
select max(price) from products;
select * from products where price=6198;
# 使用一条 --- 子查询  一条查询sql作为另一条sql语句的一部分
select * from products where price=(select max(price) from products);

