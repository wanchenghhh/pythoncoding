"""
 如果我们设置了私有的属性
   外界想要访问 该怎么办
"""
"""
  为什么要私有属性:
    保护数据不会被随意的篡改,保证安全性
    不想让外界访问

  只能间接访问
    提供公共的访问方式 
  手段就是 提供 set get函数 
     set_xxx(属性) 给这个属性设置新的值 
     get_xxx()    获取这个私有属性的值    
"""


class Girl:
    def __init__(self):
        self.name = '小美'  # 公共属性  类的外部可以访问
        self.__age = 18  # 私有属性  只能在类的内部访问

    # 获取私有的属性值
    def get_age(self):
        return self.__age

    # 设置私有的属性值
    def set_age(self, age):
        # 加入控制逻辑 保证数据安全
        if age < 0 or age > 200:
            print('年龄是非法的,不能作为女孩处理！')
        else:
            self.__age = age  # 合法数据 完成 赋值操作


# 创建对象
girl = Girl()
# 访问name
print(girl.name)
# 查看年龄
print(girl.get_age())
# 修改年龄
girl.set_age(35)
print(girl.get_age())
girl.set_age(300)
print(girl.get_age())
