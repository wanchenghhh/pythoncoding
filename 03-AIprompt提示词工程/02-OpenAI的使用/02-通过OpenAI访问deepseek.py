# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(
    api_key="sk-xxxxe",
    base_url="https://api.deepseek.com",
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