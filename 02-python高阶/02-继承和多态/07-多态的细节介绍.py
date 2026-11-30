"""
  多态的细节
"""
"""
  多态的实现条件
    1:有继承 2:有重写 3:父类引用指向子类对象 (函数调用时体现)  

    animal:Animal 表示 animal形参接收的类型是 Animal及其子类
    但是上面只是善意的提醒 无法完成校验！！

    学习一个语法 对类型的校验 
     isinstance(对象,类型)  True 对象 属于 这个类型
                           Fallse 对象 不属于这个类型 
"""


class Animal:
    def call(self):
        print('叫....')


class Dog(Animal):  # 有继承
    def call(self):
        print('旺~旺~旺~')  # 有重写


class Cat(Animal):
    def call(self):
        print('喵~~~喵~~喵~~')


class Lv(Animal):
    def call(self):
        print('啊~额~哦~额~')


class Cow(Animal):
    def call(self):
        print('牟！！~')


class LaBa:
    def call(self):
        print('滴滴滴滴滴滴滴滴滴滴滴滴')


def make_sound(animal: Animal):  # 形参是父类 实参是子类 相当于使用  animal = Dog()
    #  animal:Animal 表示 animal形参接收的类型是 Animal及其子类
    if isinstance(animal, Animal):
        animal.call()
    else:
        print('该对象不是动物！！不能动物叫')


# 测试:
dog = Dog()
make_sound(dog)

laba = LaBa()
make_sound(laba)

cat = Animal()
cat.call()