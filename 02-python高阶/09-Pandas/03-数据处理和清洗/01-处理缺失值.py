"""
  完成对 清洗数据.csv的处理
"""
# 导入 pandas 用于数据的接收和处理 分析
import pandas as pd

# 读取清洗数据.csv文件
df = pd.read_csv(
    "../清洗数据.csv",
    sep=',',
    encoding='utf-8'
)
print(f'打印原始数据,缺失值部分展示NaN')
print(df)

print('=======查看缺失值==========')
#  df.notnull()  二维判断数组 不是空的都是True 是空都是 False
print(f'统计非缺失值:\n{df.notnull().sum()}')
"""
统计非缺失值:
A    3
B    2
C    4
dtype: int64
"""
print(f'统计缺失值:\n{df.isnull().sum()}')
"""
统计缺失值:
A    2
B    3
C    1
dtype: int64
"""
print("==========处理缺失值 (会把删除后的信息存入副本里) ================")
print('删除包含缺失值的行')
print(df.dropna()) # 删除整行的缺失值
"""
删除包含缺失值的行
     A    B     C
0  1.0  5.0   9.0
3  4.0  8.0  12.0
"""
print("删除全部是缺失值的行")
print(df.dropna(how='all')) # 删除整行是 NaN 缺失值的
"""
     A    B     C
0  1.0  5.0   9.0
1  2.0  NaN  10.0
2  NaN  NaN  11.0
3  4.0  8.0  12.0
"""

print("=========填充缺失值 (产生副本)===============")
print('用0来补缺失值')
print(df.fillna(0))
print('用均值补')
print(df.fillna(df.mean())) # 按照 列的均值 进行填充