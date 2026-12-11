"""
  数据处理
     有一个比较重要的操作 就是分组聚合处理
"""
import pandas as pd

# 读取文件数据
df= pd.read_csv('../分组聚合数据.csv')
# 打印原始数据
print(df)

# 对数据进行分组聚合
print('按照产品分类分组计算总销售额:')
print(df.groupby('产品')['销售额'].sum())
#  sum(销售额)      group by 产品
"""
产品
A    400
B    450
C    330
Name: 销售额, dtype: int64
"""
print("按照产品和地区分组计算统计 查看求和")
print(df.groupby(['产品','地区'])['销售额'].sum())
print(df.groupby(['产品','地区'])['销售额'].mean())
print("按照产品和地区分组计算统计 查看求和  平均值")
#  agg操作
print(df.groupby(['产品','地区'])['销售额'].agg(['sum','mean']))

print('==========数据透视表==================')
print('按照产品分类分组计算总销售额:')
pivot_df=df.pivot_table(index='产品',values='销售额',aggfunc=sum)
print(pivot_df)

pivot_df2=df.pivot_table(index=['产品','地区'],values='销售额',aggfunc=['sum','mean'])
print(pivot_df2)