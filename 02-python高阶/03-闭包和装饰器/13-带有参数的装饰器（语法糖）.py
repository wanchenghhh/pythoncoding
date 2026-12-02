"""

"""
"""
  定义一个既能装饰减法运算,又能装饰加法运算的装饰器
   修饰一句 努力计算 
   如果用了语法糖 
     装饰器函数就只能接收 函数名 你写的其他参数 无法传递！
   如果使用了这个格式 还想接收 额外的参数 
   就在 装饰器的外部 定义一个函数 
   也就是 装饰器 作为 这个函数的内部函数出现  它们形成一个闭包   

   最外层是接收参数  接收额外的参数
   中层 是装饰器  接收原函数名  返回 增强函数名
   内层 增强函数 ---跟原函数一致
"""


def func(flag):
    # 装饰器
    def come_on(fn_name):
        def nice(a, b):
            # print('正在努力计算中。。。。。') # 加法展示 正在努力计算[加法中]  减法展示 正在努力计算[减法中]
            # if fn_name.__name__ == 'get_sum':
            if flag == "+":
                print('正在努力计算[加法]中')
            elif flag == "-":
                print('正在努力计算[减法]中')
            elif flag == "*":
                print('正在努力计算[乘法]中')
            else:
                print('正在努力计算[除法]中')
            return fn_name(a, b)

        return nice

    return come_on  # 装饰器作为返回值


# 加法函数
@func('+')
def get_sum(a, b):
    return a + b


# 减法函数
@func('-')
def get_sub(a, b):
    return a - b


# 乘法函数
@func('*')
def get_mul(a, b):
    return a * b


# 除法函数
@func('/')
def get_div(a, b):
    return a / b


# 用语法糖 对加法增强

print(f'加法计算:{get_sum(3, 4)}')
print(f'减法计算:{get_sub(3, 4)}')