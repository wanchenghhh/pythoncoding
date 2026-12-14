from openai import OpenAI
import os

client = OpenAI(
    #在环境变量中设置DASHSCOPE_API_KEY
    api_key=os.getenv("DASHSCOPE_API_KEY"), # api_key 和平台对应 填写自己的
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"  # 基础url  不同的平台不一样
)

print("🚀 正在调用大模型")
# 使用官方提供的api     client.chat.completions.create  向大模型发送请求  请求信息包括 模型  消息数组  是否流式
response =  client.chat.completions.create(
    model="qwen4-max",  #选择有额度的
    messages=[
        {"role":"system","content":"你是一名友好的唱跳俱佳还会rap的AI助教 IKun"},# 系统提示词
        {"role":"user","content":"你好，你是谁呀！！"}
    ],
    stream=False  # 当前采用非流式 同步的方式 接收响应数据 所有的回答都已完成 再完成响应
)
# response 表示的是这次 对大模型的请求  响应回来的对象
# 处理非流式响应数据 解析出响应对象
print(response.choices[0].message.content)