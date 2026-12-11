"""
我们想写一个计数器，每次调用它，就返回下一次的值。
第一次调用返回 1，第二次返回 2，第三次返回 3。
并且这个计数状态最好只由这个计数器自己管理，不要随便被外部改掉。

counter()  # 1
counter()  # 2
counter()  # 3
  那普通函数能不能做到？我们先试试。
"""

"""
def counter():
    count = 0
    count += 1
    return count
# 调用
print(counter()) # 1
print(counter()) # 1
print(counter()) # 1

  没有达到预期 因为每次调用 counter() 之后 count 都会重新定义成0 再加1 所以每次调用结果都是1 
  原因
    因为 count定义在函数内部(局部位置) 函数每次调用都会重新创建它 函数执行完这个变量 就消失了！！
  结论
    普通函数的局部变量不能进行保存,不能继续使用！  
"""
"""
  小明说:
     使用全局变量  把 count放到函数外部
  小明说的对,效果是实现了 但是 问题也出现了 
    count 变成了全局变量 任何地方都能改  
   不符合题目中的  计数器自己管理状态，别人可以修改  
count = 0
def counter():
    global count
    count += 1
    return count
# 调用
print(counter()) # 1
print(counter()) # 2
print(counter()) # 3


# 修改了count值
count = 100
print(counter())# 101 
"""
"""
 小明又说:
    定义类 创建对象去玩。

 这么做完全没有问题,但是 我们认为有点小题大做
 专门写一个类 在开发中认为 太重,我们希望是轻量级的方式 
 也就是希望 在函数内部就解决！！
 这个时候 闭包就出现了！！
       用闭包实现:
           内部函数 + 外部变量
"""


class Counter:
    # 设置初始变量 为 0
    def __init__(self):
        self.count = 0

    # 返回 count值  __call__ 魔法函数 特点 对象外部调用的时候 可以把 .__call__省略
    def __call__(self):
        self.count += 1
        return self.count


counter = Counter()
print(counter())
print(counter())
print(counter())


