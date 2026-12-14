# 导入OpenAI包
from openai import OpenAI
client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)
resp = client.chat.completions.create(
    model="deepseek-r1:1.5b",
    messages=[{"role": "user", "content": "你好，请问1+1=?"}],
    stream=False
)
print(resp.choices[0].message.content)
