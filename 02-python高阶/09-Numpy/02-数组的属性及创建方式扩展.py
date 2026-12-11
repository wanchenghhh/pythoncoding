"""
  数组的属性及随机数扩展
"""
"""
介绍两个知识点  
  numpy数组的属性信息
     ndim 维度   shape 形状 size 元素总个数 dtype 数据类型
  如何生成整数随机数   
      np.random.randint(1,10,形状)
  种子的概念
     种豆得豆 种瓜得瓜 
     种什么种子开什么花     
"""
import numpy as np

# 生成整数随机数   np.random.randint(low,high) 生成了一个随机数[low,high)
#    np.random.randint(low,high,形状) 生成了一个随机数[low,high)
a1 = np.random.randint(1,10,(4,))
print(a1)
# 生成二维数组
a2 = np.random.randint(1,10,(3,3))
print(f'a2维度:{a2.ndim},a2形状:{a2.shape},a2元素个数:{a2.size},a2数据类型:{a2.dtype}')
print(a2)



# 设置种子后 随机的规律就固定下来
np.random.seed(10)
a3 = np.random.randint(1,10,(3,3))
print(a3)

