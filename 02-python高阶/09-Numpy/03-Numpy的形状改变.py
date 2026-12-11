"""
  讲解numpy数组的形状改变
     1:形状的改变 reshape(形状)
     2:转置操作
       对于二维数组来说 就是 行转列 列转行
       .T
     3:展平操作  二维 展平为一维的
       ravel() 展平为一维 返回的是视图  里面数据和原数组的数据是共享的
       flatten()展平为一维 返回的是副本 修改副本不会影响原数组
     4:resize() 参考原数组的内容 生成新的形状

"""
import numpy as np
# 创建数组
a1 = np.arange(1,13,1)
print(f'初始数组a1:{a1},a1的形状:{a1.shape}')

# 形状的改变 转换成二维数组  (3,4)
a2 = a1.reshape(3,4)  # 元素的数量要对应 一致！
print(f'a2\n{a2}')
print(f'a2的形状:{a2.shape},a2的维度:{a2.ndim},a2的元素个数:{a2.size},a2的数据类型:{a2.dtype}')

# a2 形状是(3,4) 转置操作 (4,3)
a3 = a2.T
print(f'a3\n{a3}')
print(f'a3的形状:{a3.shape},a3的维度:{a3.ndim},a3的元素个数:{a3.size},a3的数据类型:{a3.dtype}')
"""
转置底层
  (0,0) --->(0,0)
  (0,1) --->(1,0)
  (0,2) --->(2,0)
  (1,2) --->(2,1)
"""
print("=========展平为一维=============")
# 二维展平为一维
a4 = a2.ravel()
print(f'a4\n{a4}')
print(f'a4的形状:{a4.shape},a4的维度:{a4.ndim},a4的元素个数:{a4.size},a4的数据类型:{a4.dtype}')
a5 = a2.flatten()
print(f'a5\n{a5}')
print(f'a5的形状:{a5.shape},a5的维度:{a5.ndim},a5的元素个数:{a5.size},a5的数据类型:{a5.dtype}')

print("=======resize的使用 参考原数组 生成新的形状=========")
#np.resize(原数组,新形状)  参考原数组的内容 生成新的形状
a6 = np.resize(a2,(2,7))
print(f'a6\n{a6}')
print(f'a6的形状:{a6.shape},a6的维度:{a6.ndim},a6的元素个数:{a6.size},a6的数据类型:{a6.dtype}')


print("===========扩展=============")
a7 = a1.reshape(2,2,3)  # 形状是一个三维的
print(f'a7\n{a7}')
print(f'a7的形状:{a7.shape},a7的维度:{a7.ndim},a7的元素个数:{a7.size},a7的数据类型:{a7.dtype}')
"""
 1 坐标 0 0 0 
 2 坐标 0 0 1
 3 坐标 0 0 2
 4 坐标 0 1 0 
 5 坐标 0 1 1
 6 坐标 0 1 2 
 7 坐标 1 0 0 
 8 坐标 1 0 1
 9 坐标 1 0 2
 10 坐标 1 1 0
 11 坐标 1 1 1
 12 坐标 1 1 2
"""
a8 = a7.T
print(f'a8\n{a8}')
print(f'a8的形状:{a8.shape},a8的维度:{a8.ndim},a8的元素个数:{a8.size},a8的数据类型:{a8.dtype}')
              # (3,2,2)