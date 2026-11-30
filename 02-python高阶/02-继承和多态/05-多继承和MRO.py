"""
  多继承和MRO
"""
"""
  单继承 
    一个子类 只继承了一个父类
  多继承
    一个子类同时继承多个父类,多个父类的属性和方法同时拥有
  语法
    class 子类(父类1,父类2):
        pass
  通过 MRO语法  子类.__mro__ 
  可以查看 多继承时 按照什么顺序查找方法
  规则 子类优先于父类 左边优先于右边      

"""


class Father:
    def fishing(self):
        print("喜欢钓鱼~~🎣")

    def skill(self):
        print('会赚钱')


class Mother:
    def cooking(self):
        print("喜欢做饭~~🍳")

    def skill(self):
        print("会管钱")


class Child(Father, Mother):  # 父在前 母在后
    pass


# 研究多继承情况下的 调用关系
child = Child()
child.fishing()  # 来自Father
child.cooking()  # 来自Mather
child.skill()  # 会赚钱 调用Father的 说明多继承 先调用的左边的父
# 如果开发中  调用关系 是一层一层  查看一下 方法解析顺序 ----怎么去找方法
print(Child.__mro__)

