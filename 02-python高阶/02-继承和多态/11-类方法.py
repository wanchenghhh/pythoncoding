"""
  类方法的使用
"""
"""
  类方法
    不属于对象,不用通过对象调用,而是通用类调用
  适用场景
    在不创建对象的情况下,就可以完成调用。
  怎么定义
      @classmethod  标明其是类方法
      def 函数名(cls):  cls 表示当前的类
          实现的代码    
  怎么调用
     类名.类方法名(..)    
"""
class Tool:
    # 这是一个类属性
    __count = 0

    def __init__(self,name):
        self.name = name
        Tool.__count += 1
    # 设计一个类方法 打印 count的值
    @classmethod
    def show_tools_count(cls):
        print(f'工具创建了{cls.__count}个')


# 如果 类属性 是私有的  现在又想要访问到！！不想创建对象来完成访问
#  我只想 通过 类 来 调用  就得使用 类方法来完成
# 调用类方法
Tool.show_tools_count()
tool1 = Tool("🔧")
tool2 = Tool("🔨")
tool3 = Tool("🔩")
tool4 = Tool("✂️")
Tool.show_tools_count()


