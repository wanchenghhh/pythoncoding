import re
"""
  开头匹配
   ^ 匹配以什么开头 
   $ 匹配以什么结尾 
   注意一般来说开头和结尾配合使用
"""
# 提前定义一个函数  提取结果数据
def get_date(result):
    if result:
        print(f'匹配成功:{result.group()}')
    else:
        print(f'匹配失败!')

#  ATM密码加边界
result = re.match("^\\d{6}$",'12345678')
get_date(result)# 匹配失败!
#   {m,n} :  次数>=m 并且 次数<=n
# 设计一个登录密码  长度在8位到12位之间  大小写字母数字_ 组合
result = re.match("^\\w{8,12}$",'Wjsk123456')
get_date(result)