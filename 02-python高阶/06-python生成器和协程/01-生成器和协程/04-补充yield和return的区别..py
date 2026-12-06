"""
 yield 生成器关键字
   作用:
     在生成器函数中，暂停函数,产出一个值，函数不会结束。
     底层执行原理
        函数执行中遇到了yield会暂停执行(函数挂起 保存当前的状态)
        下次迭代从暂停位置后继续执行
        有yield关键字的函数就是一个生成器函数,当进行函数调用的时候其实是产生了一个生成器对象！！
        里面的代码不会立刻执行 只有调用next才执行！！
 return 方法结束关键字
      作用  结束函数(函数的终止) 有返回值会带着返回值终止 没有 带着None终止！
      原理  遇到它就结束 后面代码不会执行
"""
def func():
    return 1
    print('嘻嘻嘻嘻')
res = func()
print(res) # 1

def func2():
    yield 1
    yield 2
    return
    yield 3

res = func2()
print(next(res))# 1
print(next(res))# 2
print(next(res))# 3