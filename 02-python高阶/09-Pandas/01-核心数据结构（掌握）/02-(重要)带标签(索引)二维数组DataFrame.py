"""
   DataFrame 是pandas最核心的数据结构
   可以把它理解成
     一个带 行索引和列标签的表格  类似于 excel和sql的表
"""
import pandas as pd

# 定义了一个 列表嵌套--二维数组
data = [
    [1,"张三",59],
    [2,"李四",88],
    [3,"王五",100]
]
# 创建一个DF对象 指定列名 和 行索引
df = pd.DataFrame(data,columns=["id","姓名","成绩"],index=["a","b","c"])
print(df)
"""
   id  姓名   成绩
a   1  张三   59
b   2  李四   88
c   3  王五  100
"""
print(f'查看df的值:\n{df.values}')  # 值是二维数组
print(f'查看df的值的类型:\n{type(df.values)}')


dict={
    '姓名':['jack','rose','tom'],
    '年龄':[18,19,20],
    '性别':['男','女','男']
}
# 通过字典方式 创建 df对象
df2 = pd.DataFrame(dict) # 字典里面的键 直接作为列名了！
print(df2)
"""
     姓名  年龄 性别
0   jack  18  男
1   rose  19  女
2   tom  20  男
"""

# 通过读取文件的方式 创建df对象
#  读取文件方式得到 df对象
df3 = pd.read_csv(
    '../students.txt',# 文件位置
    header=None,#无表头
    names=['姓名','年龄','性别','分数'], # 设置表头
    encoding='utf-8'
)
print(df3)# 没有数据的位置 都补充了 NaN



