"""
numpy数组的创建方式
"""
import numpy as np

# 回顾 一维列表
list1 = [1,2,3,4,5]
# 二维列表
list2 = [[1,2,3],[4,5,6]] # 2行3列
# 三维列表
list3 = [[[1,2],[3,4],[9,10]],[[5,6],[7,8],[9,10]],[[5,6],[7,8],[9,10]]] # 3维 两个元素 每个元素是一个2行2列的矩阵

# numpy表达一维 二维 多维数组  一旦创建是定长的 就是不能改变形状了
# 把列表转换成numpy数组
array1 = np.array(list1)
array2 = np.array(list2)
array3 = np.array(list3)
print(f'array1样子:\n{array1}')
print(f'array2样子:\n{array2}')
print(f'array3样子:\n{array3}')
# 数组的属性 维度ndim  形状 shape
print(f'array1的维度是:{array1.ndim}')
print(f'array1的形状是:{array1.shape}')
print(f'array2的维度是:{array2.ndim}')
print(f'array2的形状是:{array2.shape}')
print(f'array3的维度是:{array3.ndim}')
print(f'array3的形状是:{array3.shape}')

# 创建全0数组
a4 = np.zeros((3,4))# 3行4列
print(f'a4样子:\n{a4}')
print(f'a4的维度是:{a4.ndim}') # 2
print(f'a4的形状是:{a4.shape}')# (3,4)
print(f'a4的元素类型是:{a4.dtype}')# float64
# 创建全1数组  并制定了数据类型为 int 整数
a5 = np.ones((2,3),dtype=int)
print(f'a5样子:\n{a5}')
print(f'a5的维度是:{a5.ndim}')# 2维
print(f'a5的形状是:{a5.shape}')#(2,3)
print(f'a5的元素类型是:{a5.dtype}') # int64

print("===========按照范围 和  等差方式 创建数组==================")
# 包前不包后 np.arange(start,stop,step) 由start开始到stop 步长是step 生成数据
a6 = np.arange(0,10,2)
print(f'a6:{a6}')# a6:[0 2 4 6 8]
# 等差数列方式生成数据
# np.linspace(start,stop,num) 由start开始到stop 均匀的生成num个数据
#   start stop都要 包前包后
a7 = np.linspace(1,10,5)#
print(f'a7:{a7}')# a7:[ 1.    3.25   5.5    7.75   10.  ]
a8 = np.linspace(1,10,10)#
print(f'a8:{a8}')# a8:[ 1.  2.  3.  4.  5.  6.  7.  8.  9. 10.]


print("=============随机生成数组======================")
# np.random.rand(2,3) 生成一个2行3列的随机数组  数据范围是[0,1)小数  浮点数
a9 = np.random.rand(2,3)
print(f'a9样子:\n{a9}')
# 正态分布随机数组
a10 = np.random.randn(2,100)  # 均值0 标准差1
print(f'a10样子:\n{a10}')
