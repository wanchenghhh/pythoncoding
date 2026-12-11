"""
  矩阵乘法
"""
import numpy as np

aa = np.arange(24).reshape(2, 3, 4)
print(aa)
ab = aa.sum(axis=0)
print(f'ab:\n{ab}')
print(f'形状:{ab.shape}')

ac = aa.sum(axis=1)
print(f'ac:\n{ac}')
print(f'形状:{ac.shape}')

ad = aa.sum(axis=2)
print(f'ad:\n{ad}')
print(f'形状:{ad.shape}')

print("=======================================")
a = np.array([[1, 2],
              [3, 4]])
b = np.array([[5, 6],
              [7, 8]])
"""
  矩阵乘法
    规则 点积 
      前提 左边矩阵的列数 等于 右边矩阵的行数

    玩法 
      一行乘一列 再求和   

    1  2
    3  4

    5  6
    7  8  

    结果的第一行第一列数据:  1*5+2*7  = 19 
         第一行第二列数据:  1*6+2*8  = 22
         第二行第一列数据:  3*5+4*7  = 43
         第二行第二列数据:  3*6+4*8  = 50 

"""
print(f"矩阵乘法:\n{np.dot(a, b)}")
print(f"矩阵乘法:\n{a @ b}")