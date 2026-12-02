"""

"""
"""
  定义一个既能装饰减法运算,又能装饰加法运算的装饰器
   修饰一句 努力计算 

   如果需要 原有函数以外的参数 来实现相应功能 参数就加在装饰器的外部函数上！！--针对传统的修饰
"""


def come_on(fn_name, flag):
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


# 加法函数
def get_sum(a, b):
    return a + b


# 减法函数
def get_sub(a, b):
    return a - b


# 用传统方式 对加法增强
sum = come_on(get_sum, "+")
print(f'加法计算:{sum(3, 4)}')
sub = come_on(get_sub, "-")
print(f'减法计算:{sub(3, 4)}')