"""
  继承中的重写
"""
"""
   我们发现 兔子 狗 猫 都会叫 
   定义共性的功能 叫 call()  
   这样定义没问题,但是每种动物的叫声不一样的！
   每种动物都应该会叫 -- call() 定义在父类中是符合oop思想
   但是每种动物叫的不一样---子类中完成对该方法的特性的重写

  方法的重写
    时机: 当父类中的方法无法满足子类需求的时候,就可以采用重写方法的方式来满足需求！
    实现: 直接在子类中重新定义同名方法，这个时候方法调用出现了覆盖，在开发中这种现象称为方法重写。 

   方法的调用,遵循就近原则 ,自己有就调用自己的,自己没有就调用父类的！
"""


class Animal:
    def eat(self):
        print('吃...')

    def sleep(self):
        print('睡...')

    def call(self):
        print('动物叫')


class Dog(Animal):
    def guard(self):
        print('看门')

    def call(self):
        print('旺~旺~旺~')


class Cat(Animal):
    def catch_mouse(self):
        print('抓耗子')

    def call(self):
        print('喵~喵~喵~')


class Rabbit(Animal):
    def dance(self):
        print('跳舞')

    def call(self):
        print('嘤~嘤~嘤~')


dog = Dog()
dog.guard()  # 调用子类特有的功能
dog.eat()  # 父类定义的  子类中没有 就去调用父类的
dog.call()  # 子类重写后的 子类中有 就不会调用父类的了
print("=========")
cat = Cat()
cat.catch_mouse()
cat.call()


