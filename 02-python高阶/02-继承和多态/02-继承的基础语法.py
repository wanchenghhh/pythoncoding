"""
  继承的基础语法
"""
"""
  继承的核心思想 
    共性的抽到父类中,个性的留在子类中
    例子里面的共性
      所有动物都会吃 睡 --->放在父类Animal中 
    个性 
      狗看门 猫抓老鼠 兔子跳舞 --->放在各自的子类中

  实现继承的语法 
  class 父类:
    ...相应的共性内容
  class 子类(父类名):
    ...个性内容 
  继承实现之后,子类自动拥有父类方法和属性  

  继承的好处:
     提高代码复用性和维护性！          

"""


class Animal:
    def eat(self):
        print('吃...')

    def sleep(self):
        print('睡...')


class Dog(Animal):
    def guard(self):
        print('看门')


class Cat(Animal):
    def catch_mouse(self):
        print('抓耗子')


class Rabbit(Animal):
    def dance(self):
        print('跳舞')


dog = Dog()
dog.guard()
dog.eat()


