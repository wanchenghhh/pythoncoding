"""
  讲解生成器推导式
"""
"""
  生成器有什么特点:
    作用 产生数据,但是 里面的数据 是 一个一个一个的生产写出来！！不会一次性全部生产出来,
    你要使用 就给你生成,你不需要就不生成。
    使用完一个 就生成下一个

  生成器推导式格式:
    生成器对象 = (处理每个数据的规则 生成数据的规则/来源 )
    注意: () 不是元组 表达的是生成器对象  ()里面 生成的数据的规则信息

  怎么产生数据 (取数据) 生成器有惰性 你不要他不产生
  怎么要:
     next(生成器)  使用生成器产生一个数据  
     可以使用 for 优化 
      for 变量 in 生成器
"""
my_generator = (i ** 2 for i in range(5))
#  打印 对象名字得到的信息如下 证明上述操作得到的结果是生成器对象
print(my_generator)  # <generator object <genexpr> at 0x000001AD5181FAC0>
# 使用生成器产生一个数据
# next(生成器)
# 产生一个数据
value1 = next(my_generator)
print(value1)  # 0
# 在产生一个数据
value2 = next(my_generator)
print(value2)  # 1

print("========for来帮助生成器来完成数据的生成================")
for value in my_generator:
    print(value)

# next_value = next(my_generator) #StopIteration

#  4  9  16
"""
  next 手动取值 每次取一个 取不到会报错 StopIteration 停止生成了！
  for i in 生成器 
    底层使用 迭代器 来完成的 
    迭代器检查 当前能不能生成元素 
      如果能生成 起始还是用 next(生成器) 取出来
      如果不能生成 循环里面做了处理 直接结束了for循环！

"""