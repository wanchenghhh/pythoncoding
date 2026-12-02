"""
装饰器修饰无参有返回值的原函数
   修饰要求:
    装饰器函数参数是原函数的名字
    装饰器函数返回值是 内部修饰函数

    内部修饰函数格式要和原有函数一致！

需求:在不定长参数的原有函数求和计算结果之前,添加一个友好提示  正在努力计算中...
"""
# 装饰器函数
def show_nice(fn_name):
    # 内部修饰函数--真正增强的函数
    def nice(*args,**kwargs):
        # 增强
       print('正在努力计算中...')
       # 调用原函数
       return fn_name(*args,**kwargs)
    # 返回内部函数名
    return nice

# 原有函数
# 直接语法糖装饰器
@show_nice
#  将 args里面的元素 累加   以及  kwargs
def get_sum(*args,**kwargs):
    sum=0
    # 累加 位置不定长参数
    for a in args:
        sum+=a
    # 累加 关键字不定长参数  k=v  累加 v
    for v in kwargs.values():
        sum+=v
    return sum


s = get_sum(30,45)
print(f'计算的结果:{s}')

ss = get_sum(30,45,a=11,b=33)
print(f'计算的结果:{ss}')