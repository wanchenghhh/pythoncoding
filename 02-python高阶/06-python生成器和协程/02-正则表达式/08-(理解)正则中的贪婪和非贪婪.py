"""
 能够 正则之贪婪和非贪婪 的区别
"""
"""
   贪婪模式:   在整个表达式匹配成功的前提下 尽可能多的匹配
   非贪婪模式:  在整个表达式匹配成功的前提下 尽可能少的匹配

   正则中 
     * + 贪婪匹配  >=0  >=1
     在他们后面加 ? 变非贪婪

     常用的贪婪  .*   .+
     常用的非贪婪 .*? .+?

"""
import re

html_str = '<h1>python</h1><h1>java</h1><h1>c++</h1>'
# findall 表示 匹配所有的 贪婪
result = re.findall('<h1>.*</h1>', html_str)
print(result)  # ['<h1>python</h1><h1>java</h1><h1>c++</h1>']
# 在findall 语法匹配时如果用到了 () 设置分组 直返回分组内容
result = re.findall('<h1>(.*)</h1>', html_str)
print(result)  # ['python</h1><h1>java</h1><h1>c++']
# 我的需求是 对 每个<h1></h1> 里面内容进行获取  不能用贪婪
result = re.findall('<h1>(.*?)</h1>', html_str)
print(result)  # ['python', 'java', 'c++']