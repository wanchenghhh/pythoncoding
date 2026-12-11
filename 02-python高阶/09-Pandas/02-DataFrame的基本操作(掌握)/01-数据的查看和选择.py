"""
  DataFrame的查看和选择

"""
import pandas as pd

# 准备数据
dict={
    '姓名':['jack','rose','tom','jerry'],
    '年龄':[18,19,20,21],
    '成绩':[85.8,99.0,57.5,80.0],
    '城市':['咸阳','西安','洛杉矶','休斯顿']
}
# 创建好对象
df=pd.DataFrame(dict,index=['a','b','c','d'])
print(df)
print("================查看属性=================================")
print(f'形状:{df.shape}') #(4,4)
print(f'列名:{df.columns}')# 列索引--列名
print(f'索引:{df.index}') # 行索引
print(f'数据类型:\n{df.dtypes}')

print("\n=====================查看数据=============================")
print(f'查看前三行数据 head(行数)')
print(df.head(3))
"""
查看前三行数据 head(行数)
     姓名  年龄    成绩   城市
a   jack  18  85.8   咸阳
b  rose  19  99.0   西安
c   tom  20  57.5  洛杉矶
"""
print('查看后两行数据 tail(行数)')
print(df.tail(2))
"""
查看后两行数据 tail(行数)
      姓名  年龄    成绩   城市
c    tom  20  57.5  洛杉矶
d  jerry  21  80.0  休斯顿
"""
print("描述信息")
print(df.describe())
"""
描述信息
              年龄         成绩
    count   4.000000   4.000000   统计
    mean   19.500000  80.575000   平均值
    std     1.290994  17.316346   标准差
    min    18.000000  57.500000   最小值
    25%    18.750000  74.375000   下四分位
    50%    19.500000  82.900000   中位数
    75%    20.250000  89.100000   上四分位
    max    21.000000  99.000000   最大值
"""
print("\n=====================选择数据=============================")
# 列选择
print('选择单列 选择城市这里一列')
print(df['城市'])
"""
a     咸阳
b     西安
c    洛杉矶
d    休斯顿
Name: 城市, dtype: str
"""
print(type(df['城市']))  #  <class 'pandas.Series'>
print('选择多列 选择姓名 成绩这里两列')
print(df[['姓名','成绩']])
"""
        姓名    成绩
    a   jack  85.8
    b   rose  99.0
    c    tom  57.5
    d  jerry  80.0

"""

print("===============loc 选择==========")
print(df.loc['c'])
"""
选择的是标签所在行 
姓名     tom
年龄      20
成绩    57.5
城市     洛杉矶
Name: c, dtype: object
"""
print(df.loc[['a','c']])
"""
     姓名  年龄    成绩   城市
a  jack  18  85.8   咸阳
c   tom  20  57.5  洛杉矶
"""
print("===============iloc 选择===i index 位置索引=======")
# 取第一行
print(df.iloc[0])
# 取第二行 第三行 第三行
print(df.iloc[[1,2,3]])  # 单独选择 行索引
print(df.iloc[1:4]) # 使用切片表达式