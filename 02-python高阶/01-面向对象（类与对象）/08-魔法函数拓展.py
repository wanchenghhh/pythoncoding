# Python 中的魔法方法（特殊方法）是在特定时机被 Python 自动调用的方法，通常以双下划线 __ 开头和结尾。
# ctrl+鼠标左键点击进入源代码查看

print(1 in [1, 2, 3])
# 各种运算符 本质调用的都是对应魔法方法
print(1 + 0)
print(1 - 0)
print(1 * 0)
print(1 / 0)
print(1 // 0)
print(1 % 0)
print(1 > 0)
print(1 >= 0)
print(1 == 0)
print(1 <= 0)
print(1 < 0)
print(1 != 0)