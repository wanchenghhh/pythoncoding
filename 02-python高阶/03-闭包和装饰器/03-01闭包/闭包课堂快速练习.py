"""
  闭包课堂练习
"""
"""
题目1:
   定义一个用于求和的闭包。
    其中，外部函数有参数num1，内部函数有参数num2，然后调用，并用于求解两数之和，观察效果
"""

"""
题目2:
  我们使用闭包想做一个幂工厂，
      外部函数  给它一个指数n参数, 帮我们返回一个内部函数,
      这个内部函数接收底数x参数, 内部函数实现的功能是 计算x的n次方
      也就是 外部函数固定指数  内部函数确定底数   
"""

"""
 观察 A  B  C  D  说明一下哪些是闭包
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
    # 补全代码
    pass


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

print(say_hello("小明"))
print(say_morning("小红"))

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



