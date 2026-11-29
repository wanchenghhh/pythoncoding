"""
 讲解类的定义和对象的创建
"""
"""
  类: 是一类事物的统称,是一个抽象的概念。
  对象: 对象是类的具体体现！
  关系: 先有类,再根据类创建多个对象。

  定义类的语法:
     class 类名:
        #成员属性 本质是特殊的变量
        #成员方法 本质是特殊的函数
  创建对象的语法:
     对象名 = 类名()

  注意事项:
     类名的定义 遵循大驼峰命名法 
        首字母必须大写,每个单词首字母都大写
     pyhton3.0版本之前 
         class 类名(父类名):
         介绍一个祖宗类: object
         以前 如果定义一个类 class Student(object):    
     定义好类之后,不知道类中存放什么数据和行为,可以使用 pass 先跳过 相当于  略... 

     关于对象的注意事项
         对象名 = 类名()
          类名() 相当于在内存中new出一块空间,把这块空间的地址给类对象名
          故而打印对象名,得到是一个地址   
          每次执行都是新的对象，新的空间     
"""


# 定义一个学生类
# class Student(object):
class Student:
    pass


print(Student)  # <class '__main__.Student'> 没有地址 抽象概念
# 创建对象
stu1 = Student()
print(stu1)  # <__main__.Student object at 0x00000169717A57F
#  有地址 说明实实在在存在的

stu2 = Student()
print(stu2)  # <__main__.Student object at 0x0000020ED8CEEE90>

print(type(stu1))  # <class '__main__.Student'>  stu1的空间  对应类型 是 Student
print(type(stu2))  # <class '__main__.Student'>  stu2的空间  对应类型 是 Student

a = 10
print(type(a))  # <class 'int'>  a的数据 对应的类型 是 int

"""
扩展  内存地址 一般采用的 16进制语法 去记录 
  16进制  0-9 ABCDEF   逢16进1     2的4次方
  10进制  0-9          逢10进1
  8进制   0-7          逢8进1      2的3次方
  2进制   01           逢2进1
"""
# 想查看10进制地址   id函数 地址按照10进制进行展示
print(id(stu1))  # 1935561463792
print(id(stu2))  # 1935558219152

