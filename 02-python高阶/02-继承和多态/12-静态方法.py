"""
  静态方法
"""
"""
 在游戏类中 定义一个方法 仅仅用来显示游戏菜单
 这个方法
   就不需要访问实例信息,也不需要访问类信息
 这个方法就可以定义为 静态方法 
 定义格式
 @staticmethod
 def 静态方法名字(...):  
     pass
 调用
   因为它存在于类中
   就是类名调用
"""
class Game:
    @staticmethod
    def menu():
        print("--------")
        print("开始[x]")
        print("暂停[△]")
        print("退出[B]")
Game.menu()