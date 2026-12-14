# 导包
import requests
# post请求返回值就是响应结果
#  requests.post 发送post请求  返回值就是响应结果
response = requests.post("http://localhost:11434/api/chat",
              json={"model": "deepseek-r1:1.5b",
                    "messages": [{"role": "user", "content": "你好，请问1+1=?"}],
                    "stream": False})
print(response.json()['message']['content']) # 解析响应数据
