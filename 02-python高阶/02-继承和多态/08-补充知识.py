import random


class Vehicle:
    def horn(self):
        print("滴滴")

class Car(Vehicle):
    def horn(self):
        print("嘟嘟")

class Bike(Vehicle):
    def horn(self):
        print("叮铃铃")

vehicle = Vehicle()
car = Car()
bike = Bike()

tuple = (vehicle, car, bike)
for item in tuple:
    item.horn()

for item in  (vehicle, car, bike):
    item.horn()

for item in  (Vehicle(), Car(), Bike()):
    item.horn()




class Flyable:
    def fly(self):
        print("会飞")

class Swimmable:
    def swim(self):
        print("会游泳")

class Duck(Flyable, Swimmable):
    pass

duck = Duck()
duck.fly()
duck.swim()
# print("MRO：",Duck.__mro__,type(Duck.__mro__))
# 元组 (<class '__main__.Duck'>, <class '__main__.Flyable'>, <class '__main__.Swimmable'>, <class 'object'>)
print("MRO：", [c.__name__ for c in Duck.__mro__])
#  <class '__main__.Duck'>  类型
#  .__name__ 取出类型的名字
print(type(123)) #  <class 'int'>
print(type('abc')) # <class 'str'>
print(type('abc').__name__) # str


import math
# 定义了形状类
class Shape:
    def area(self):
        return 0
# 长方形
class Rectangle(Shape):
    # 诞生长方形的时候 就要设置 宽和高
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

class Circle(Shape):
    # 圆形要知道半径
    def __init__(self, r):
        self.r = r
    def area(self):
        #   math.pi
        return math.pi * self.r ** 2
#  形状Shape对象列表 ！！！！    长方形对象   圆形对象    长方对象
shapes = [Rectangle(3, 4), Circle(2), Rectangle(5, 6)]
# 计算多个不同形状的面积和
sum = 0
for shape in shapes:
    # 获取每个形状的面积
    a = shape.area()
    sum += a  # 面积的累加
    print(f"{type(shape).__name__}: {a:.2f}")
print(f"总面积: {sum:.2f}")

# 练习7 真实场景通知
# 题目要求：
#   1. Notification 有 send() 方法
#   2. Email、SMS、WeChat 继承并实现 send()
#   3. 写 send_all(notifications) 批量发送
#   4. 新增一种通知方式，验证无需修改原函数

class Notification:
    def send(self, msg):
        raise NotImplementedError

class Email(Notification):
    def send(self, msg):
        print(f"邮件发送：{msg}")

class SMS(Notification):
    def send(self, msg):
        print(f"短信发送：{msg}")

class WeChat(Notification):
    def send(self, msg):
        print(f"微信发送：{msg}")

def send_all(notifications,msg):
    """
        批量发送
        :param notifications: 多个渠道对象 列表对象  SMS,WeChat,Email
        :param msg:  发送的信息内容 字符串对象
        :return: 不需要返回 主要完成发送
    """
    # 遍历渠道列表
    for notifi in notifications:
        notifi.send(msg)
# 调用方法
notifications = [SMS(), WeChat(), Email()]
# 全渠道通知
send_all(notifications,'明天记得上自习！')