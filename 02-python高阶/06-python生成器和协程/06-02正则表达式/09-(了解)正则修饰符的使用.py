import re

"""
  match 从头开始匹配 返回第一个 如果匹配失败 返回None 
  match(正则,字符串,修饰符)

   re.I  设置当前匹配 忽略大小写
   re.S  设置.能够匹配上 \n
"""
# 演示不区分大小写的匹配
data = re.match('^a8D9$', 'A8d9', re.I)
print(data.group())

# 演示.真正匹配到任意字符包含\n: re.S
print('------------------------')
my_str = '123\n456\n789'
print('------------------------')
data = re.match('.{7}', my_str)
print(data)  # None
print('------------------------')
data = re.match('.{7}', my_str, re.S)
print(data.group())  # 123\n456