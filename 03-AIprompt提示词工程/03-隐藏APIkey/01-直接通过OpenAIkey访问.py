# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(
    #要提前设置环境变量  OPENAI_API_KEY
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "你是一个ikun的小黑子，专门用来黑ikun"},
        {"role": "user", "content": "你是谁~~"},
    ],
    stream=False
)

print(response.choices[0].message.content)