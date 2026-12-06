import re
"""
  匹配多个字符规则 
   字符*  次数>=0
   字符+  次数>=1
   字符?  次数=0 或者 次数=1
   {m}   次数=m
   {m,n} 次数>=m 并且 次数<=n 
"""
# 提前定义一个函数  提取结果数据
def get_date(result):
    if result:
        print(f'匹配成功:{result.group()}')
    else:
        print(f'匹配失败!')
#   字符*  :  次数>=0
result = re.match(".*",'1酷暑s卡d会回溯')
get_date(result) # 成功  1酷暑s卡d会回溯
result = re.match(".*",'')
get_date(result)# 成功
print("="*300)
# 字符+  :  次数>=1
result = re.match(".+",'1酷暑s卡d会回溯')
get_date(result)# 成功 1酷暑s卡d会回溯
result = re.match(".+",'')
get_date(result)# 失败
print("="*300)
# 字符?  : 次数==0 或 次数==1
result = re.match(".?",'1酷暑s卡d会回溯')
get_date(result)# 匹配成功:1
result = re.match(".?",'')
get_date(result)#匹配成功:
print("="*300)
#   {m}   :  次数==m
result = re.match("\\d{6}",'123456')
get_date(result)# 匹配成功:123456   设置ATM密码没有对整体的数据进行位数限制 缺少边界的设置
#   {m,n} :  次数>=m 并且 次数<=n
# 设计一个登录密码  长度在8位到12位之间  大小写字母数字_ 组合
result = re.match("\\w{8,12}",'Wjsk123456')
get_date(result)