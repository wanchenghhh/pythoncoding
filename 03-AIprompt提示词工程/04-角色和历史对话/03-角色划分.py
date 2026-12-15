"""
LLM中 角色划分
   System: 系统角色，用于设置LLM的背景信息和规则。  设定框架
   User: 用户角色，用于输入用户的问题或指令。       提供问题
   Assistant: 助手角色，用于生成LLM的回复。       生成回复
"""

"""
  ollama包 访问本地Ollama模型
  ****  openai包  OpenAI公司指定的访问标准,大部分的云端模型都支持该包
  dashscope包 访问阿里云的模型
"""

# print(response.output['text'])
# 导包
from openai import OpenAI
# 提供提示词  System Prompt
sp = """
你是一个快递信息提取专家,能够根据用户输入的快递地址、人名、手机号信息把对应的实体抽取出来,并以json格式返回.
示例如下:
'''
张明远，138-1234-5678
广东省深圳市南山区科技园南区高新南一道1000号腾讯大厦18层 1806室 
'''
你返回：
{
    "name": "张明远",
    "phone": "13812345678",
    "address": "广东省深圳市南山区科技园南区高新南一道1000号腾讯大厦18层 1806室"
}
需要注意，对于用户的输入，你只返回上述的json格式，不要返回任何其他内容。
"""
up = """
李小明
151-9876-5432
北京市海淀区中关村大街1号海龙大厦8层805室
东西是一份文件，已经封装好了。寄普通快递就行，麻烦寄出后把单号发我一下，谢谢啦！
"""


# 1: 创建客户端
client = OpenAI(
    # 配置阿里百炼的 API 地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
#2: 创建对话
response = client.chat.completions.create(
    model="qwen4-max",# 模型名
    # 消息对话列表 --数组  包含 多个消息对象的信息
    messages=[
        {"role": "system", "content": sp},
        {"role": "user", "content": up}],
    stream=False  # 不开启流式输出  直接返回最终的结果！！！
)
# 里面包含了 模型的输出结果 id 还有模型的回复 token的消耗  从对象中看到模型的回复结果
print(response.choices[0].message.content)
