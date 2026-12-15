"""
  简单对话中 使用少样本技术 提高模型理解能力
   主要用于 需要特定的输出格式！！
"""
from openai import OpenAI
# 系统提示词
sp = "你是一个专业的信息提取助手,请抽取用户输入中的产品名称和核心卖点两个字段,格式为JSON.不要输出任何多余的解释,只输出JSON"
# 示例
few_shot_examples=[
    # 示例1 -- 开发中业务需求的格式！！！
    {
        "user":"MacBookPro高效节能,性能强大,适合牛马工作使用.",
        "assistant":'{"产品名称":"MacBookPro","产品卖点":"高效节能,性能强大"}'
    },
    # 示例2
   {
        "user":"联想笔记本拥有RTX4060独立显卡,畅玩游戏,丝滑流畅",
        "assistant":'{"产品名称":"联想笔记本","产品卖点":"畅玩游戏,丝滑流畅"}'
    }
]
# 用户真实录入
input_text = '华为MatepadPro,高清大屏,长效续航,你的好帮手.'
# 设置客户端
client = OpenAI(
    # 访问阿里云
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 初始化消息列表  因为消息列表中要添加示例！！
messages =[{"role": "system", "content": sp}]

# 循环遍历  few_shot_examples
for example in few_shot_examples:
    messages.append({"role": "user", "content": example["user"]})
    messages.append({"role": "assistant", "content": example["assistant"]})

# 添加用户输入
messages.append({"role": "user", "content": input_text})

# 开始对话
response = client.chat.completions.create(
    model="qwen4-max",
    messages=messages,
    stream=False
)
# 打印模型回复
print(response.choices[0].message.content)
