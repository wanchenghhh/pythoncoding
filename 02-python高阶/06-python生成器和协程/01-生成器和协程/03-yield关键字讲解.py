"""

"""


def g(n):
    for i in range(n):
        return i


# print(g) #没有用yield关键字 <function generator at 0x000001D99D4872E0>
# 函数还是函数
# print(g(5))# 在函数状态下 函数名(传参)----调用函数
"""
 创建生成器的方式二
    只要在def函数中 加上 yield关键字 当前函数在调用的时候就变身为 生成器！！！

  通过代码发现 yield 作用
     暂停当前函数 并带着值返回到 next()调用处  
"""


def generator(n):
    for i in range(n):
        yield i ** 2
        print(f"yield暂停恢复后执行{i}")


print(generator)  # 借用了函数的地址 <function generator at 0x000001BFBAEEC4A0>
print(generator(5))  # 产生了生成器对象 <generator object generator at 0x000001BFBAB4AA80>
#    generator(5) 相当于  (i**2 for i in range(5))
g = generator(5)  # g 接收一个生成器对象！
# 用next获取
# print(next(g)) # 0
# print(next(g)) # 1
# print(next(g)) # 4
# print(next(g)) # 9
# print(next(g)) # 16

# 使用 for 处理
for n in g:
    print(n)
