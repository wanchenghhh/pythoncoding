"""
  闭包课堂练习
"""
"""
题目1:
   定义一个用于求和的闭包。
    其中，外部函数有参数num1，内部函数有参数num2，然后调用，并用于求解两数之和，观察效果
"""


# 定义外部函数  接收的 第一个加数
def add(num1):  # num1 就是 自由变量
    # 定义内部函数
    def sum(num2):  # num2 是内部函数局部变量
        return num1 + num2

    return sum


# 先调用外部函数
sum = add(5)  # 相当于 sum函数中 确定了第一个加数
print(sum(3))  # 3 传入的第二个参数  6
print(sum(6))  # 6 传入的第二个参数  11
print(sum(7))  # 7 传入的第二个参数  12
print(sum(5))  # 5 传入的第二个参数  10
# 下面写法可以 不建议
print(add(5)(3))  # 8
"""
题目2:
  我们使用闭包想做一个幂工厂，
      外部函数  给它一个指数n参数, 帮我们返回一个内部函数,
      这个内部函数接收底数x参数, 内部函数实现的功能是 计算x的n次方
      也就是 外部函数固定指数  内部函数确定底数   
"""


# 定义接收 指数的函数
def make_power(n):  # n 指数 次幂
    # 内部函数
    def power(x):  # x 底数
        return x ** n

    return power


square = make_power(2)
cube = make_power(3)
# 求 平方
print(square(3))  # 3的平方
# 求立方
print(cube(3))  # 3的立方

"""
 观察 A是  B不是   C不是   D是  说明一下哪些是闭包
"""


# A
def outer():
    x = 10

    def inner():
        return x

    return inner


# B
def outer():
    x = 10

    def inner():
        return 20

    return inner


# C
def outer():
    x = 10

    def inner():
        return x

    return x


# D
def outer(x):
    def inner():
        return x

    return inner


"""
补全 make_adder，使它返回一个函数，该函数把传入的参数加上 n。

"""


def make_adder(n):
    def adder(m):
        return m + n

    return adder


add5 = make_adder(5)
add10 = make_adder(10)

print(add5(3))  # 8
print(add10(3))  # 13

"""
运行下面的代码，输出是什么？

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}，{name}！"
    return greet

say_hello = make_greeter("你好")
say_morning = make_greeter("早上好")

print(say_hello("小明")) # 你好小明
print(say_morning("小红")) #早上好小红

"""

"""
思考一个问题 
 下面代码中，outer() 执行完后，x 会被销毁吗？f() 和 g() 输出什么？

def outer():
    x = 0

    def f():
        return x

    def g():
        nonlocal x
        x += 1
        return x

    return f, g

f, g = outer()
print(f())
print(g())
print(g())
print(f())





"""



