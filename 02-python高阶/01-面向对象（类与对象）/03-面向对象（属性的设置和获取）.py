"""
  学习 如何设置属性
  学习 如何获取属性
"""
"""
  对象的属性
    就是对象里面的存储的数据！
    属性是对象的固有特征,属于每个对象，每个对象的属性可以不一样。
  设置对象属性的语法
    对象名.属性名 = 属性值     属性值就是一个数据
  获取属性值
    对象名.属性名       
      赋值接收  变量 = 对象名.属性名  还可以 直接打印  print(对象名.属性名)
  属性一定要先设置再使用  
  对象的属性是属于某个对象的,具备了隔离性。  

  ------
 对象名.属性名 获取属性的方式  外部获取方式 
 在开发者 类中定义方法也可以访问 成员属性！！ 
"""


# 定义类
class Student:
    pass


# 创建对象
stu1 = Student()
# 设置stu1的属性
stu1.name = '小明'
stu1.age = 18
# 获取属性 直接打印
print(f'stu1这位同学的姓名:{stu1.name},的年龄:{stu1.age}')
# 如果获取了没有设置属性会报错
# print(f'stu1的身高:{stu1.height}')# AttributeError: 'Student' object has no attribute 'height'
print("=" * 100)



stu2 = Student()
# 设置 stu2的属性
stu2.name = '小蔡'
stu2.age = 6
print(f'stu2这位同学的姓名:{stu2.name},的年龄:{stu2.age}')
