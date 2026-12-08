use my_db;
/*
  DQL-进阶篇
    排序  order by  asc 升序  desc 降序
  使用:
  select * from 表名
     order by 字段名 asc|desc
  默认是asc升序
  如果多个字段参与排序,先按照前面的排序,
          前面的排序结果相同再按照后面的排序
  排序一般写到语法的末尾！！
 */
-- 查询所有商品 按照评分从高到低
select *
from products
order by score desc;
-- 查询所有商品 按照评分从高到底 评分相同的 按照价格排序
select *
from products
order by score desc, price;

/*
   聚合函数
      也叫统计函数  分组函数
   count()  统计行数
   sum()    求和
   avg()    平均值
   max()    最大值
   min()    最小值
 怎么使用
  select 聚合函数(列名) from....
 */

# 统计自营店铺 的 平均评分
select avg(score)
from products
where is_self = '自营';
select avg(score)
from products
where is_self = '非自营';

# 针对评分  求评分总数量  最高评分 最低评分 总评分 平均评分
select count(score) 评分总量,
       max(score)   最高评分,
       min(score)   最低评分,
       sum(score)   总评分,
       avg(score)   平均评分
from products;
#  count(score) 结果是11 我总共15条 数据
# count() 有特点 不统计 null 值
# 统计商品的数量
select count(*)
from products;
select count(id)
from products;
select count(0)
from products;


/*
  分组  group by
  使用:
  select 分组字段名,聚合函数(字段名) from ... group by 分组字段名
  一定记住 分组的目的是为了聚合！！！
         先分组 后聚合！！
  值为 null 也会被分成一组
 */
# 查询自营店铺和非自营店铺的平均评分
#   按照 is_self 字段分组  最什么样的聚合 求平均分
select is_self, avg(score)
from products
group by is_self;

# 不想要 null 值这一组？  is_self是null的不参与分组
select is_self, avg(score)
from products
where is_self is not null
group by is_self;

# 统计每个分类中商品的数量
select category_id, count(*)
from products
group by category_id;

# 统计每个分类中 自营和非自营商品的数量
select category_id, is_self, count(*)
from products
where category_id is not null
group by category_id, is_self;

#  统计 出每个分类商品的平均价格
select category_id, avg(price)
from products
where category_id is not null
group by category_id;

# 我们还想对 分组查询后的结果 做筛选
#  where 是分组前执行的 里面写的条件针对表中的条件  绝对不能写聚合函数
#  having 是分组后执行的 里面写的条件针对分组后的结果 可以使用聚合函数结果
#  加到 group by后面
select category_id, avg(price)
from products
where category_id is not null
group by category_id
having avg(price) < 1000;

/*
  limit 关键字  mysql方言
    limit n  -- 从头开始取n条数据
    limit m,n  -- 从索引m 开始 取n条
  索引 是从0开始
 */
select * from products;
 # 第一页
select * from products limit 5;  # 从头开始取5条数据
select * from products limit 0, 5; # 从索引0开始 取5条数据
# 第二页
select * from products limit 5,5; # 从索引5开始 取5条数据

# 第三页
select * from products limit 10,5; # 从索引10开始 取5条数据


/*
  select 书写顺序
  select
      distinct 字段 聚合函数
   from
        表
  where
        对表中数据进行条件筛选
  group by
         对分组字段进行分组
  having
         对分组后的结果进行筛选
  order by
        对结果进行排序
  limit
        对结果进行分页

 执行顺序
     select -- 展示
         分组字段,聚合函数 ⑤
     from --- 找表 ①
     where --- 从表中选出符合条件 ②
     group by --- 根据表中查询出来的进行分组 ③
         聚合函数  -- 对分组后的数据进行聚合    ④
         having -- 对分组后的结果进行筛选   ⑥
     order by  -- 对结果进行排序   ⑦
     limit     -- 对结果进行分页   ⑧
 */

