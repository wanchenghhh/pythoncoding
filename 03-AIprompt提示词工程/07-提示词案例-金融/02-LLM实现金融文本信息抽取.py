"""



"""
import json

# 1：准备样本和 待处理数据
# 示例 -- 公司给的文本信息
exam =  {
        'content': '2023-01-10，股市震荡。股票古哥-D[EOOE]美股今日开盘价100美元，一度飙升至105美元，随后回落至98美元，最终以102美元收盘，成交量达到520000。',
        'answers': {
            '日期': ['2023-01-10'],
            '股票名称': ['古哥-D[EOOE]美股'],
            '开盘价': ['100美元'],
            '收盘价': ['102美元'],
            '成交量': ['520000'],
        }
    }
# 字典数据  content 表示待处理文本  answers 表示 提取后的信息 --json格式！！

# 准备待处理数据
sentences = [
    '2025-02-15，寓意吉祥的节日，股票佰笃[BD]美股开盘价10美元，虽然经历了波动，但最终以13美元收盘，成交量微幅增加至460,000，投资者情绪较为平稳。',
    '2025-04-05，市场迎来轻松氛围，股票盘古(0021)开盘价23元，尽管经历了波动，但最终以26美元收盘，成交量缩小至310,000，投资者保持观望态度。',
]
# 2:导包
from openai import OpenAI
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 3 构建提示词
system_prompt=("你是一个专业的金融文本信息抽取助手，完成信息的抽取任务，我给你个句子,你需要提取句子中的股票相关的信息,并且输出json格式！！"
               " 如果句子中没有股票相关的信息,请直接输出没有相关信息！！")
# 将exam['answers'] 转换为json格式
json_str = json.dumps(exam['answers'],ensure_ascii=False) #
#  其实就是让LLM 有角色 知道自己干啥  知道怎么干！！提供示例
messages = [{"role": "system", "content": system_prompt},
           {"role": "user", "content": exam['content']},
           {"role": "assistant", "content":json_str}]

# 4 调用大模型 循环处理每个句子
for sentence in sentences:
    print(f'当前句子: {sentence}')
    # 拼接 学习示例 和新的提问
    current_messages = messages + [{"role": "user", "content": sentence}]
    result = client.chat.completions.create(
        model="qwen4-max",
        messages=current_messages,
        stream=False
    )
    print(result.choices[0].message.content)
