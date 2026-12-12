"""
  匹配函数 match 介绍
"""
"""
 什么正则表达式
    表达正确规则的式子 
     一般体现  是一个由特殊字符串组成的 这种规则 也称为 模式   

  1:导入re模块
  2:匹配数据 
  3:处理数据 

  match函数
     两个参数  match(正则表达式,要匹配的字符串)
     特点:
       只能从头开始匹配  只能返回第一个匹配成功内容 
      匹配成功:
          返回匹配对象 需要从匹配对象.group() 获取匹配信息
      匹配失败:
           返回None   

      match 从头匹配字符串 返回是一个Match对象 匹配失败是None 
      匹配出来的数据--称为捕获到的内容   网兜 
        group()    查看捞到的所有内容
        group(1)  规则中第一组内容 ()
        可以根据规则中() 来选择捕获的内容
"""
# 1:导包
import re

# 2: 准备一个要匹配的字符串
big_str = "66黑马程序员月薪过万的都是77黑马"
# 匹配一下 当前 big_str中有没有出现黑马
# result = re.match('程序员',big_str) #None
result = re.match('(\\d{2})(黑马)', big_str)  # 匹配 两个数字开头的黑马 \d没错 只是希望我们语法写的更好 就写\\d
# print(result,type(result))
if result:  # 如果值是None 默认False  如果值有具体内容就是True
    print(f'匹配成功:{result.group()}')
    print(f'匹配成功:{result.group(2)}')
else:
    print("匹配失败")