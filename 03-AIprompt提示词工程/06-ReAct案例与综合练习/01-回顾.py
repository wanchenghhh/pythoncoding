"""
回顾知识点1：
   列表-->字符串
   字符串-->列表
回顾知识点2：
    continue  跳出本次循环,继续下一次循环
    break     终止当前循环,结束循环
    return    代表函数的结束,如果有返回的内容 带着值返回,没有默认返回None
回顾知识点3：
   for 循环
   for in range(1,6)  生成一个数字序列 从1到5
假如我有列表  steps = ['step1','step2','step3']
我   for step in steps:
      print(step)

做一个任务
    实现大模型回答用户的问题
      qwen4-max  模型名
    这个月有几个法定节假日

 模型的知识只存在于模型调试完毕那时，无法主动自己联网的，很多能力它都不具备
   比如 获取当前时间 获取最新的资讯  获取最新年份节假日 获取天气预报
"""
list1 = ['jack', 'rose', 'mike']
# 列表-->字符串  中间用换行符隔开
str1 = '\n'.join(list1)
print(str1)
str2 = '\t'.join(list1)
print(str2)
# 字符串-->列表
str3 = '2016-10-23'
list2 = str3.split('-')
print(list2)

from openai import OpenAI
client = OpenAI(
    # 选择阿里的地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)
# 大模型交互函数
def call_qwen(prompt):
    result = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {"role": "user", "content": prompt}
        ],
        stream=False
    )
    return result.choices[0].message.content

if __name__ == '__main__':
    prompt = '这个月有几个法定节假日？'
    print(call_qwen(prompt))


