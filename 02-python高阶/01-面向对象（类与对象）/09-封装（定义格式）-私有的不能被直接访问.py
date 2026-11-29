"""
  理解 私有属性和私有方法
"""
"""
  在python可以为属性和方法设置私有的权限，
        也就是某个属性和方法在外面无法直接访问 
  怎么做呢
    使用 双下划线 __ 只需要在属性或者方法名的前面加上__下划线 就私有化了     
    私有属性
      __属性名  私有的在内部访问 要加上__
    私有方法
      __方法名()

    私有的数据外部无法直接访问  

"""


class Girl:
    def __init__(self):
        self.name = '小美'
        self.__age = 18

    # 内部的函数--私有了
    def __show_info(self):
        print(f'姓名:{self.name},年龄:{self.__age}')


# 创建对象
gilr = Girl()
# 访问name属性
print(gilr.name)
# 访问 age属性 私有化之后 外界不知道你有这个age属性！
# print(gilr.__age)# 'Girl' object has no attribute 'age'
# 调用 show_info方法
gilr.__show_info()  # 私有了外界根本不知道有 所以报错