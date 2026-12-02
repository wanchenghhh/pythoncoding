"""
装饰器修饰无参无返回值的原函数
   修饰要求:
    装饰器函数参数是原函数的名字
    装饰器函数返回值是 内部修饰函数

    内部修饰函数格式要和原有函数一致！

需求:在无参无返回值的原有函数求和计算结果之前,添加一个友好提示  正在努力计算中...
"""
# 装饰器函数
def show_nice(fn_name):
    # 内部修饰函数--真正增强的函数
    def nice():
        # 增强
       print('正在努力计算中...')
       # 调用原函数
       fn_name()
    # 返回内部函数名
    return nice

# 原有函数
# 直接语法糖装饰器
@show_nice
def get_sum():
    a = 10
    b = 20
    sum = a + b
    print(f'sum求和结果是:{sum}')

# 第一种玩法
# sum = show_nice(get_sum)
# sum()
get_sum()