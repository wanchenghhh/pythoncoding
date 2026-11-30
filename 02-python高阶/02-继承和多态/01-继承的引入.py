"""

"""
"""
猫 狗 兔子 
  思考具备什么样的行为
  共同点  都会吃 都会睡
  各自特点
    狗   会看门
    猫   抓耗子
    兔子  会跳舞 
  代码重复  难以维护  --- 继承的作用 就是解决代码重复性和难以维护问题  
"""
class Dog:
    def eat(self):
        print('吃...')
    def sleep(self):
        print('睡...')
    def guard(self):
        print('看门')

class Cat:
    def eat(self):
        print('吃...')
    def sleep(self):
        print('睡...')
    def catch_mouse(self):
        print('抓耗子')

class Rabbit:
    def eat(self):
        print('吃...')
    def sleep(self):
        print('睡...')
    def dance(self):
        print('跳舞')
