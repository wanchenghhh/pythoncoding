"""
  匹配函数 search 介绍
"""
"""
 什么正则表达式
    表达正确规则的式子 
     一般体现  是一个由特殊字符串组成的 这种规则 也称为 模式   

  1:导入re模块
  2:匹配数据 
  3:处理数据 

  search函数
     两个参数  search(正则表达式,要匹配的字符串)
     特点:
       从整体开始匹配  返回第一个匹配成功内容 
      匹配成功:
          返回匹配对象 需要从匹配对象.group() 获取匹配信息
      匹配失败:
           返回None   

      返回是一个Match对象 匹配失败是None 

"""
# 1:导包
import re

# 2: 准备一个要匹配的字符串
big_str = "66黑马程序员月薪过万的都是7黑马月薪过万"
# 搜索一下 当前 big_str中有没有出现月薪过万
result = re.search('月薪过万', big_str)
print(result, type(result))
if result:  # 如果值是None 默认False  如果值有具体内容就是True
    print(f'匹配成功:{result.group()}')
else:
    print("匹配失败")