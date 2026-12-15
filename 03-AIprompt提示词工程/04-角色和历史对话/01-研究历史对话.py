# 导入OpenAI包
from openai import OpenAI
client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)
resp = client.chat.completions.create(
    model="deepseek-r1:1.5b",
    # 在消息这里把历史对象记录加进来
    messages=[{"role": "user", "content": "你好，请问小明有24个苹果,他想分享给3个人,每个能分多少个苹果?"},
              {"role": "assistant", "content": "每个人能分8个苹果"},
              {"role": "user", "content": "你好，如果分享给4个人呢？"}],
    stream=False
)
print(resp)
print(resp.choices[0].message.content)
