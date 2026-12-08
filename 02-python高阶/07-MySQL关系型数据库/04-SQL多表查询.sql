use my_db;

# 插入一条数据
INSERT INTO products
VALUES (13, '百草味紫皮腰果',9,NULL,NULL,NULL);
#  category 里面四条数据  除了 4 家居 没有被引用 其他都被 products里面关联了
#  products 里面 13条数据  只有13号数据 没有被引用

/*
   多表联查
   # 查询  商品信息以及它的分类信息
   如果直接让两张表联查 可以查到数据 但是有很多脏数据！！！
   为什么有脏数据？
         13*4=52
   直接的连接查询 会把两张表里面所有数据都查出来 并且进行交叉组合！！
   我们一般把这种查询 成为 笛卡尔积！！
*/
select * from products;
select * from products,category;
# 这么做叫 无条件连接查询  是有很多脏数据 ！！！
# 学习 连接查询！！来解决脏数据

/*
  连接查询语法 其实就是要对笛卡尔积加条件

  内连接查询  inner join
    求两个表中 关联数据的
   语法:
     select 字段列表 from 表1 inner join 表2 on 两个表的关联条件
     select 字段列表 from 表1,表2 where 两个表的关联条件
 */
# 查询商品表和分类表关联数据  结果是12行  有关联的数据
#  隐式内连接  就是没有体现 关联式子  inner join
select * from products,category where products.category_id=category.id;
# 显式内连接 体现 关联式子  inner join ...on
select * from products inner join category on products.category_id = category.id;
# 内连接查询的是 关联数据！！！

/*
  我会要 某个表中所有数据 以及另一个表关联数据！！！
  左外连接！！ 保证查询到左表的所有数据 以及 和 右表的关联数据

  左外连接查询  left join
    求两个表中 左表所有数据以及右表关联数据
   语法:
     select 字段列表 from 表1 left join 表2 on 两个表的关联条件
 */

#  查询 所有的商品信息 以及关联的分类信息  13条数据 左边表全部都查询到了  右边表没有查询到的 用null填充
select * from products left join category on products.category_id = category.id;
# 使用别名来玩
select p.*,c.* from products p left join category c on p.category_id = c.id;

select p.*,c.* from products p right join category c on p.category_id = c.id;

