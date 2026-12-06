"""
 理解单个字符匹配规则
"""
"""
为了避免 这里找我麻烦 语法是单杠 写的时候要求我们写\\
  d  digit 数字  \\d   0-9 0123456789
  s  space 空白  \\s 空格 \t \n
  w  word  单词  \\w a-zA-Z_汉字
  . 匹配任意一个字符 
"""
import re

# 为了方便定义对结果处理函数
def get_data(result):
    if result:
        print(f'匹配成功:{result.group()}')
    else:
        print(f'匹配失败')

# 演示代码
# . 匹配任意一个字符 \n 不能匹配
result = re.match('...','小豆子')
get_data(result)
result = re.match('.','\n')
get_data(result)
# [字符] 匹配括号里面包含的字符 [abc] 匹配的这一个字符是 a或b或c
result = re.match('[a-z][\\d]','b7A')
get_data(result)
# [^字符] 除了[]里面以外的一个都行
result = re.match('[^\\d]','b7A')
get_data(result)
# [^\\d]  [^0-9]  \\D 匹配非数字

# \\s 匹配空白  \\S 匹配非空白字符
result = re.match('阳\\s光\\s彩\\s','阳 光\n彩\t虹小白马')
get_data(result)
# \\w 单词字符  \\W 非单词字符
#result = re.match('\\w\\w\\w\\w\\w\\w','ayo不错哦')
result = re.match('\\w{6}','ayo不错哦')
get_data(result)
result = re.match('\\W',',')
get_data(result)


