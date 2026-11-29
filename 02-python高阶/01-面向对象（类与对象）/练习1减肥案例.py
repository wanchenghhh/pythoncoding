"""
  减肥案例:
    需求 小明 初始体重100KG 开始减肥
    每跑一次步 减0.5kg
    每吃一顿饭 加 2kg
   按照面向对象的思维去玩
     定义类
        类名 Person
        属性  name weight  初始化 __init__
        方法  run()跑步 eat() 吃饭
     创建对象
"""
class Person:
    # 初始化函数
   def __init__(self, name, weight):
       self.name = name
       self.weight = weight
   # 跑
   def run(self):
       # 对属性进行操作
       self.weight -= 0.5
       print(f'{self.name}跑步一次,减了0.5kg,当前重量:{self.weight}kg')
   #吃
   def eat(self):
       self.weight += 2
       print(f'{self.name}大吃一顿,增加2kg,当前重量:{self.weight}kg')

# 创建对象
xm = Person('小明',100)
xm.run()
xm.eat()
xm.eat()
print("===================")
xh = Person('小红',60)
xh.run()
xh.run()
xh.run()
xh.run()
xh.run()
xh.eat()
