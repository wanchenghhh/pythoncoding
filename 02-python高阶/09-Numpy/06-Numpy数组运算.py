import numpy as np

# 数组基础运算要求  任意两个数组 形状一致
a = np.array([1, 2, 7, 15])
b = np.array([5, 6, 7, 8])

print("数组a:", a)
print("数组b:", b)

# 数组和标量的运算  标量就是一个单独的值
print(f"数组a+2:{a + 2}")

# 算术运算  相同位置做运算
# print(np.add(a, b))
print("加法:", a + b)  # 加法:
print("减法:", a - b)  # 减法:
print("乘法:", a * b)  # 乘法:
print("除法:", a / b)  # 除法:
print("整除:", a // b)  # 整除:
print("取余:", a % b)  # 取余
print("幂运算:", a ** 2)  # 幂运算:

# 比较运算 每个元素都做比较
print("大于比较:", a > 2)  # 大于比较: [False False  True  True]
print("等于比较:", a == b)  # 等于比较: [False False  True False]
print("a<b 比较:", a < b)  # 等于比较: [True   True  False False]

# 二维数组一样的  都遵循  索引相同的进行运算 形状必须相同 ！！！



