"""
   子类继承父类的属性
"""
"""
   1:子类可以自动拥有父类的属性
       在子类内部 self.属性名 
       在外部使用 子类对象名.属性名 
     也继承了父类的魔法函数  魔法函数也可以重写，重写之后就只能调用子类的
   2:Dog 想增加一个属性 sex 性别 个性属性  
     设计方案 保留父类的属性，再增加子类自己的属性
   3: 记住一个语法 想要在子类中要父类的东西,喊一声 super() 就可以了 
     super() 可以调用父类的任何方法(不包括私有的) 
     在开发中 super()经典场景
       super().__init__()  在完成子类属性的初始化的同时先完成父类属性的初始化  
"""
# 定义了一个父类 设计了两个属性 name  age
class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age

# 定义了一个子类 继承 父类
class Dog(Animal):

    def __init__(self, name, age,sex):
        # self.name = name
        # self.age = age  能不能再子类的__init__函数中调用父类的 __init__函数呢？
        # 想调用父的__init__函数  呼叫父亲 super()
        super().__init__(name,age)# 调用父类的 init函数
        self.sex = sex

    # 实现一个方法 __str__ 返回对象中的数据
    def __str__(self):
        return f'{self.name}, {self.age}岁,性别:{self.sex}'

# 创建Dog对象
dog = Dog('旺财',6,'公')
print(dog.name)# dog里面没有 定义name属性 可以访问说明 对象的属性实现了继承
print(dog.age)# dog里面没有 定义age属性 可以访问 说明 对象的属性实现了继承
print(dog)