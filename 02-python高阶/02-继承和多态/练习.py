"""
  mro 的鬼魅练习
"""
"""
  mro 决定方法执行顺序
    规则:
      有子优先子,有父优先左
    咱们的练习:
      mro 顺序  D--->B --->C--->A
    注意 一旦有多继承 super()就不再是以前的语义了
      super()调用 就要按照mro顺序了 也就是有了调用链路之后  
    B的super() 其实调用的是 C的！ 
"""
class A:
    def hello(self):
        print("A")
class B(A):
    def hello(self):
        super().hello()
        print("B")
class C(A):
    def hello(self):
        super().hello()
        print("C")
class D(B,C):
    def hello(self):
        super().hello()
        print("D")

d = D()
d.hello()
print(D.__mro__)