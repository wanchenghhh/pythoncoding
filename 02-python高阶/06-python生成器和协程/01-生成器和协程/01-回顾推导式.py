"""
 推导式
   my_list = [处理每个数据的表达式  需要的数据源]
 推导式目标
    生成带数据的容器  批量生成 立即生成
    批量一次性生成！
"""
# 列表推导式
my_list = [i for i in range(1000000)]
print(my_list)
# 集合推导式
my_set = {i for i in range(10)}
print(my_set)
# 字典推导式
my_dict = {i:i for i in range(10)}
print(my_dict)