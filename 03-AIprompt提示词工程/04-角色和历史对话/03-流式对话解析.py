"""
  流式  瀑布式 一点点加载出来的  底层理解为 成语接龙
    一点一点给出答案  有点想 生成器
  非流式直接给答案

"""
from openai import OpenAI
# 1: 创建客户端
client = OpenAI(
    # api_key='',  # 平台密钥  如果在系统环境中配置了OPENAI_API_KEY，则可以不填
    # 配置提供云端大模型的服务平台地址
    # 配置阿里百炼的 API 地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
#2: 创建对话
stream = client.chat.completions.create(
    model="qwen4-max",# 模型名
    # 消息对话列表 --数组  包含 多个消息对象的信息
    messages=[{"role": "user", "content": "你好，请问1+1=?"}],
    stream=True  # 开启流式输出  直接返回stream流
)
# 流式 是 一点点的数据到达  我要一点一点接收  所以用for循环处理
for chunk in stream:
  # print(chunk)# ChatCompletionChunk 补全对话块对象
   if len(chunk.choices):
       print(chunk.choices[0].delta.content,# 获取流式对话片段内容
             end='',
             flush=True)# 立刻刷新缓存中内容
