"""
  研究一下在计数器案例中 为什么要 使用nonlocal关键字！
         可以在内部函数中修改外部函数的值
         只有修改的时候加 不修改不用加
"""
# 闭包的实现:  外部变量+内部函数
# 1:定义外部函数 (外部变量  + 内部函数 + 返回内部函数)
def make_counter():
    # 1.1 定义外部变量 计数器 count
    count = 0  # 自由变量

    #1.2 定义内部函数  如果内部函数想访问外部函数的变量   需要做一个声明 我要访问的变量是外部函数的
    def counter():
        # global count #不行！！ 函数外部的全局
        nonlocal count  # 访问的是内部函数所属的外部函数的变量 --自由变量
        count += 1
        return count  #返回 修改 计数器

    # 1.3 返回内部函数名字(地址) (为了方便 外部的调用)
    return counter

# 2测试
# 2,1先调用外部函数
counter = make_counter()
# 2.2 反复多次调用内部函数
print(counter())# 1
print(counter())# 2
print(counter())# 3