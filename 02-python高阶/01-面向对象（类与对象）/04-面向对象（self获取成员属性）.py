"""
  学习 如何设置属性
  学习 如何获取属性
"""
"""

  属性一定要先设置再使用  
  对象的属性是属于某个对象的,具备了隔离性。  

  ------
 对象名.属性名 获取属性的方式  外部获取方式 
 在开发者 类中定义方法也可以访问 成员属性！！
 self.属性  内部获取方式  
"""


# 定义类
class Student:
    # 定义一个函数 show_info 要展示 类中定义的属性
    def show_info(self):  # 成员方法属于对象 self 当前对象
        # 如何访问当前对象的属性--通过self 完成内部访问成员
        print(f'这位同学的姓名:{self.name}')
        print(f'这位同学的年龄:{self.age}')


# 创建对象
stu1 = Student()
# 设置stu1的属性
stu1.name = '小明'
stu1.age = 18
# 成员 方法内部获取
stu1.show_info()

print("=" * 100)
stu2 = Student()
# 设置 stu2的属性
stu2.name = '小蔡'
stu2.age = 6
stu2.show_info()
