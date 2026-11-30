"""
 多态的引入
"""
"""
  多态的作用:
     提高复用性 在python中是提高 函数的复用性！！
  python中的多态
     同一个函数,随着传入的子类对象不同，可以实现不同的功能   
"""
class Animal:
    def call(self):
        print('叫....')

class Dog(Animal):
    def call(self):
        print('旺~旺~旺~')

class Cat(Animal):
    def call(self):
        print('喵~~~喵~~喵~~')

class Lv(Animal):
    def call(self):
        print('啊~额~哦~额~')

class Cow(Animal):
    def call(self):
        print('牟！！~')

# 设计一函数  函数 就是传入动物 让这只动物叫！！
# 有一种动物 就应该设计一个函数
# def make_dog_sound(dog):
#     dog.call()
# def make_cat_sound(cat):
#     cat.call()
#  有了多态 可以只设计一个函数  ！！！父类接收子类对象！！！！ 就叫python中多态
def make_sound(animal):
    animal.call()

# 测试:
dog = Dog()
cat = Cat()
lv = Lv()
cow = Cow()
make_sound(dog)
make_sound(cat)
make_sound(lv)
make_sound(cow)
