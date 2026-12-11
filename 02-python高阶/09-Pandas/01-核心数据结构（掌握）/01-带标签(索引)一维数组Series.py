"""
  学习创建 带标签(索引)的一维数组
"""
#导包
import pandas as pd

# 创建一个带标签的一维数组对象  (自动带位置索引)
s1 = pd.Series([10,20,30])
print(f's1:\n{s1}\n,类型:{type(s1)}')
"""
s1:
0    10
1    20
2    30
dtype: int64

"""
# 类型:<class 'pandas.Series'>
# 创建一个自定义标签(索引)的一维数组  index设置自定义的索引  还可以设置name属性
s2 = pd.Series([10,20,30],index=['a','b','c'],name='年龄')
print(f's2:\n{s2}\n')
"""
s2:
a    10
b    20
c    30
Name: 年龄, dtype: int64
"""

# 从字典创建 字典中的key 自动作为标签索引了！！
s3 = pd.Series({"语文":99,"数学":98,"英语":150},name='成绩单')
print(f's3:\n{s3}\n')
"""
s3:
语文     99
数学     98
英语    150
Name: 成绩单, dtype: int64
"""
# s3 Pandas一维数组对象  获取里面存的所有值
print(f'获取s3中所有值:{s3.values}') # 获取s3中所有值:[ 99  98 150]
print(f'获取s3存的所有索引:{s3.index}') #获取s3存的所有索引:Index(['语文', '数学', '英语'], dtype='str')

# 我能不能获取 英语成绩呢？
print(f'获取英语成绩:{s3['英语']}')