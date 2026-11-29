"""
  讲解
     如何定义成员方法
     self 是什么
"""
"""
  定义类
  class 类名(父类名):
  class 类名: # 不写默认 object
    # 成员属性  本质是一个特殊的变量
    # 成员方法  本质是一个特殊的函数    函数第一个参数必须有且是 self 

  成员方法定义
     就是以前学习函数定义,只不过第一参数是 self
  self 是什么呢？

  函数不调用不执行  
  学习调用:
     成员方法是属于对象的一个成员！！
     想要调用成员方法必须先创建对象
     对象名=类名()
     对象名.方法名() self 不作为参数传递 特殊参数！

  通过打印 self 得知,它的值就是当前调用对象的地址  

  self 就表示当前的对象，谁调用self所在函数,self就是谁 

"""


class Student:
    # 定义成员方法就是定义一个函数 只是第一参数叫self 其他都一样
    def study(self):
        print(f'{self}正在学习AI大模型~')

    def sleep(self):
        print(f'{self}学习外眯一会儿~')


# 调用函数
# 创建对象
stu1 = Student()
# 打印对象地址
print(f'stu1的地址是:{stu1}')  # <__main__.Student object at 0x0000018DE70C57F0>
stu1.study()  # <__main__.Student object at 0x0000018DE70C57F0>正在学习AI大模型~

print("=" * 100)

stu2 = Student()
# 打印对象地址
print(f'stu2的地址是:{stu2}')  # <__main__.Student object at 0x0000020DF9C39590>
stu2.study()  # <__main__.Student object at 0x0000020DF9C39590>正在学习AI大模型~