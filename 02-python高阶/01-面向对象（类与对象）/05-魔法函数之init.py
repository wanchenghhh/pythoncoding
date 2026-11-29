"""
  学习 init  完成初始化 魔法函数
"""
"""
   什么是魔法函数？ 在python有特殊魔法的函数
     特点
       1:  样子 __魔法函数名__(...)
       2:  在特定情况下自动调用,不能进行手动调用

   吐槽之前 对象属性 定义访问的问题 
   1:对象的属性,都是在创建完对象之后,一个一个去完成了赋值，
     如果对象有100个属性 要赋值100次！
     每个对象都要去赋值, 100个对象 创建100个对象,每个对象完成100次赋值处理。
   2:函数内部访问成员属性,如果这个对象没有定义这个成员属性,就报错！因为名字容易写错。
     在外部调用属性的时候 没有任何限制

   以上问题 我们都可以使用一个魔法方法  __init__() 来解决  
   来完成 对象成员变量初始化的 
   执行时机: 
        每次创建对象的时候都会执行 __init__()魔法函数
         也就是 类名()的时候    自动调用  

"""


class Student:
    # 定义魔法函数
    def __init__(self, name, age):
        print('>> 我是 __init__() 魔法函数,是自动触发的')
        # 完成内部属性的赋值
        self.name = name
        self.age = age
        self.class_name = '三年二班'  # 定义通用属性


# 创建对象
# stu1 = Student() # TypeError: Student.__init__() missing 2 required positional arguments: 'name' and 'ag
stu1 = Student("小明", 18)
stu2 = Student('小蔡', 6)

# 访问
print(f'stu1 姓名:{stu1.name},年龄:{stu1.age}')
print(f'stu2 姓名:{stu2.name},年龄:{stu2.age}')