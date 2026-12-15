"""
  ollama包 访问本地Ollama模型
  ****  openai包  OpenAI公司指定的访问标准,大部分的云端模型都支持该包
  dashscope包 访问阿里云的模型
"""
# import dashscope
# dashscope.api_key = ''
#
# response = dashscope.Generation.call(
#     model='qwen-max',
#     messages=[
#         {'role': 'system', 'content': 'You are a helpful assistant'},
#         {'role': 'user', 'content': '你是谁？'}
#     ]
# )
#
# print(response.output['text'])
# 导包
from openai import OpenAI
# 1: 创建客户端
client = OpenAI(
    # api_key='',  # 平台密钥  如果在系统环境中配置了OPENAI_API_KEY，则可以不填
    # 配置提供云端大模型的服务平台地址
    # 配置阿里百炼的 API 地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
#2: 创建对话
response = client.chat.completions.create(
    model="qwen4-max",# 模型名
    # 消息对话列表 --数组  包含 多个消息对象的信息
    messages=[{"role": "user", "content": "你好，请问1+1=?"}],
    stream=False  # 不开启流式输出  直接返回最终的结果！！！
)
print(response) # 得到是一个 ChatCompletion 补全对话 对象
# 里面包含了 模型的输出结果 id 还有模型的回复 token的消耗  从对象中看到模型的回复结果
print(response.choices[0].message.content)


