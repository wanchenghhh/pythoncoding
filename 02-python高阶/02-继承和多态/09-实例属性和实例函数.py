"""
  演示实例属性和实力函数
"""
"""
 实例 其实就是对象  
   类中是可以定义
     实例属性和实例函数的  属于！！！！！对象！！！！！
     由对象来访问 

   实例属性特点:
      每个对象都有自己的一份,相互之间隔离的  
      定义:
          可以在类中定义      一般 __init__函数中 self.属性名定义
          也可以在类外面定义   对象名.属性名 
      访问:
          在类的内部  self.属性名
          在类的外部  对象名.属性名  
   实例方法(函数) 
     在类中定义,第一参数必须是self   
     访问语法 对象名.函数名(...)      
"""


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f'我的名字是:{self.name},年龄是:{self.age}')


s1 = Student('曹金', 41)
s2 = Student('德刚', 56)

print(s1.name, s2.name)
s1.name = '曹云金'
print(s1.name, s2.name)
s1.info()
s2.info()

