"""
  默认情况下
     定义一个对象,打印对象 出来的是对象的地址值
"""
class Girl:
    pass
girl = Girl()
print(girl)# <__main__.Girl object at 0x000001E2956057F0>

"""
  如果我们定义了函数 没有调用 而是打印函数的名字 我们瞅一瞅是啥
"""
def show():
    num = 10
    print(num)
print(show) #  <function show at 0x000001D9670EC4A0>
#  函数在python 是被当成 一个一个对象看待了  它可以像变量一样 完成 传递！ 赋值！ 返回！
# 函数 完成赋值
a = show
print(a) # <function show at 0x0000020202E0C4A0>
a() # 函数调用

# 举例 函数当做参数传递
list1 = ['a','xss','aa']
def fun(s):
    return len(s)
list1.sort(key=fun)

# 如果想要当成一个值传递不要加括号

# 返回 其实指的是 可以在 函数  return 后面 return 一个函数名  --- 闭包中讲解

