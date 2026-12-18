"""
做一个天气小助手，可以回复天气问题
"""
from datetime import datetime
from openai import OpenAI
import random

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


def get_current_date():
    return datetime.now().strftime("%Y-%m-%d")


def get_user_location():
    """获取用户所在地"""
    return random.choice(["南京", "合肥", "杭州"])


def get_weather(city, date):

    return f"{city}，{date}，天气：晴天；气温：25℃；空气湿度：50%；AQI：11"


# 注册工具
TOOLS = {
    "get_current_date": get_current_date,
    "get_user_location": get_user_location,
    "get_weather": get_weather
}


def call_qwen(prompt):
    """调用模型获取回答"""
    result = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt}]
    )

    return result.choices[0].message.content


def parse_model_output(output):
    thought = ""
    action = ""
    action_input = ""

    lines = output.split('\n')

    for line in lines:
        line = line.strip()  # strip 去除字符串前后空格和回车符
        if line.startswith("Thought:"):
            thought = line.replace("Thought:", "").strip()
        elif line.startswith("Action:"):
            action = line.replace("Action:", "").strip()
        elif line.startswith("Action Input:"):
            action_input = line.replace("Action Input:", "").strip()

    return thought, action, action_input  # 返回的是元组 (thought, action, action_input)


def react(question):
    # 中间上下文记录
    steps = []
    # 最大迭代次数
    max_count = 5

    for i in range(1, max_count + 1):
        print("\n--------------------------")
        print(f"第{i}次调用")
        context = ""
        for step in steps:
            context += step + "\n"

        print("context:", context)
        print()

        prompt = f"""
                                    你是一个使用ReAct范式的智能代理，必须严格按以下格式输出：
                                    【输出格式（必须一字不差的遵守）】
                                    Thought: <你的思考过程>
                                    Action: <只能从 [get_current_date, get_user_location, get_weather] 中选择，或在确定答案后填写 Final Answer>
                                    Action Input: <如果Action是动作名称，则填写该工具的输入参数；如果Action是Final Answer，则填写最终答案>

                                    当前上下文：
                                    {context}

                                    问题：{question}

                                    【工具说明】
                                    - get_current_date
                                      作用：获取当前日期
                                      传入参数：无
                                      返回结果：当前日期如：2026-02-11
                                    - get_user_location
                                      作用：获取用户所在地城市名
                                      传入参数：无
                                      返回结果：城市名，如：南京
                                    - get_weather
                                      作用：获取指定城市指定日期的天气
                                      传入参数：城市名字符串如南京, 日期字符串如2026-02-02
                                      返回结果：天气字符串，如：南京，天气：晴天；气温：25℃；空气湿度：50%；AQI：11

                                    【核心说明】
                                    - 如果未知用户所在城市，需要调用get_user_location获取城市，如果已知城市信息，可以不调用工具’
                                    - 如果未知日期，需要调用get_current_date获取今天的日期从而推算用户需求的时间，如果已知时间，则可以不调用工具
                                    - 如果用户要求查询天气，需要调用get_weather获取天气

                                    【正确示例】
                                    - 示例1（调用工具）：
                                      Thought: 要回答今天的天气，我需要先知道今天的日期。
                                      Action: get_current_date
                                      Action Input: 
                                    - 示例2（输出最终答案）：
                                      Thought: 已经查询今天是2026-02-26，天气是晴天25度，可以给出最终答案。
                                      Action: Final Answer
                                      Action Input: 2026年2月26日，南京天气晴天，温度25度，很舒服
                                    """
        model_result = call_qwen(prompt)

        thought, action, action_input = parse_model_output(model_result)
        print("解析，模型的思考是：", thought)
        print("解析，模型要求的动作是：", action)
        print("解析，模型要求的动作传入参数是：", action_input)

        if not thought and not action:
            print("解析失败...")
            continue

        steps.append(f"思考：{thought}")
        steps.append(f"动作：{action}")

        # 模型没有调用工具的能力，但是可以告知我们需要调用谁，我们来调用工具函数
        if action == "Final Answer":
            print("流程结束，最终结果：")
            print(action_input)
            return action_input

        if action in TOOLS:
            if action == "get_current_date":
                tool_result = TOOLS[action]()  # 调用工具
            elif action == "get_user_location":
                tool_result = TOOLS[action]()  # 调用工具
            else:
                city = action_input.split(",")[0].strip()
                date = action_input.split(",")[1].strip()
                tool_result = TOOLS[action](city, date)

            print("工具调用结果：", tool_result)
            steps.append(f"工具调用结果：{tool_result}")
        else:
            print(f"模型要求的工具：{action}，不存在")
            continue


if __name__ == '__main__':
    react("杭州今天的天气")
