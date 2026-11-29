"""
   烧烤案例
"""
"""
  烧烤案例:
     完成 食物 烧烤操作  

   面向对象思想   
     准备 食物 定义成类
     类名: food
     属性: 名字 name 
          状态 state='生的' 
          时间 time = 0 
          调料 seasonings = [] 
     函数: 
       初始化 
         __init__(self,name)  
           需要传递食材名称 其他属性采用默认值
      查询每个食材状态
         __str__(self)

       烤几分钟 函数
         fire(self,time)  烤一次的定时 
       加调料
         add_seasonings(self,s))  s调料的名称    

"""


class Food:
    # 初始化函数
    def __init__(self, name):
        self.name = name
        self.state = '生的'
        self.time = 0
        self.seasonings = []

    # 返回打印数据
    def __str__(self):
        return f'{self.name} 烤了:{self.time}分钟，加了调料:{self.seasonings}，当前的状态:{self.state}。'

    # 烤一次 函数
    def fire(self, time):
        self.time += time  # 累计时间
        # 开始烤
        if 0 <= self.time <= 3:
            self.state = '生的'
        elif 3 <= self.time <= 7:
            self.state = '半生不熟'
        elif 7 <= self.time <= 12:
            self.state = '熟了'
        else:
            self.state = '已经焦了,烤糊了'

    #  加调料
    def add_seasonings(self, s):
        self.seasonings.append(s)  # 加调料


# 测试
yz = Food('羊腰子')
print(yz)
yz.fire(4)
yz.add_seasonings('孜然')
yz.add_seasonings('辣椒面')
yz.fire(3)
yz.add_seasonings('盐')
print(yz)
print("=================================")
ym = Food('玉米🌽')
ym.fire(3)
ym.add_seasonings('蜂蜜水')
ym.fire(2)
ym.add_seasonings('辣皮子')
ym.fire(5)
print(ym)
print("=================================")