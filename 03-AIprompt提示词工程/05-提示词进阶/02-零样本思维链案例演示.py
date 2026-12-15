"""
 零样本思维链案例演示
     告诉ai模型,你不要直接给我答案,而是要一步一步的思考,让我看你的思考过程，最后给答案！
     怎么做
       只要在你的提示词中体现出 step by step 一步步思考 就可以了！

"""

from openai import OpenAI
# 系统提示词
sp = "你是一个爱思考的助手,回复问题请一步一步的进行思考,并在回复的答案中体现每一步思考过程,最后再告诉我答案！"

# 用户真实录入
input_text = '9.9和9.10  谁更大？'
# 设置客户端
client = OpenAI(
    # 访问阿里云
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 初始化消息列表  因为消息列表中要添加示例！！

# 开始对话
stream = client.chat.completions.create(
    model="qwen4-max",
    messages=[
        {"role": "system", "content": sp},
        {"role": "user", "content": input_text}
    ],
    stream=True
)
# 打印模型回复
for chunk in stream:
    if len(chunk.choices):
        print(chunk.choices[0].delta.content, end="",flush=True)# 打印模型回复
