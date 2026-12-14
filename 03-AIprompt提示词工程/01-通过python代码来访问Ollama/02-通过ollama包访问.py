from ollama import chat
response = chat(model="deepseek-r1:1.5b",
                messages=[{"role": "user", "content": "你好，请问1+1=?"}],
                stream=False)
print(response['message']['content'])
