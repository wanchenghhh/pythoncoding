"""
  统计计算
"""
import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print("数组:\n", arr)
print("总和:", np.sum(arr))
print("每列总和:", np.sum(arr, axis=0))  # 分别求每列的和  得到的是每列的和  [12 15 18]
print("每行总和:", np.sum(arr, axis=1))  # 分别求每行的和  得到的是每行的和 [ 6 15 24]

print("平均值:", np.mean(arr))# 平均值: 5.0
print("标准差:", np.std(arr)) # 2.58
print("方差:", np.var(arr))  # 6.67

print("最小值:", np.min(arr)) # 1
print("最大值:", np.max(arr)) # 9
print("最小值索引:", np.argmin(arr))# 0
print("最大值索引:", np.argmax(arr))  # 8