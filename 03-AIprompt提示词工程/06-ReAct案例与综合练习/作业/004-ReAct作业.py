"""
ReAct:推理+行动
1. 实现ReAct智能体（天气小助手,车票查询），需要提供工具【必练】
  1. 获取当前日期（如用户未指定日期，则通过这个函数获取当天日期，用于支撑用户提到的明天、后天等信息）
  2. 获取用户所在地（如用户未提供出发地，则用这个函数获取城市作为出发地）
  3. 查询车票（传入出发地、目的地、日期）返回车票信息（内容随意编造即可）
"""
# 导包
from openai import OpenAI
from datetime import datetime
import json

# 得到客户端
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

#获取当前日期函数
def get_current_date():
    return datetime.now().strftime("%Y-%m-%d")

#获取用户所在地天气
def get_weather(location):
    return f"{location}的天气信息是：晴天，温度25度"

# def userplan(news):
#     dictnews= json.loads(news)
#     location=dictnews['出发地']
#     destination=dictnews['目的地']
#     return location,destination

# 查询车票
def check_ticket(news):
    #传进来的是一个json格式的：出发地：南京，目的地：武汉，日期：2026-12-18
    # new1=news.split("，")
    #
    #
    dic=json.loads(news)
    # dic=eval(news)
    location=dic['出发地']
    destination=dic['目的地']
    date=dic['日期']

    return f"'{date}日期，从{location}到{destination}的车票信息是有2趟，具体信息如下：'\n '1. 车次：G1234，时间：09:00-12:00，价格：120元'\n'2. 车次：G5678，时间：14:00-17:00，价格：150元'"

#设置工具函数白名单
Tools={
    "get_current_date": get_current_date,
    # "userplan": userplan,
    "get_weather": get_weather,
    "check_ticket": check_ticket
}

#大模型交互
def call_qwen(prompt):
    response = client.chat.completions.create(
        model="qwen4-max",
        messages=[{"role": "user", "content": prompt}],
        stream=False
    )
    return response.choices[0].message.content

#react函数
def react(question):
    print('用户问题是：', question)
    print('react流程开始')

    steps=[]

    for i in range(1,6):
        print(f'第{i}轮推理开始')
        #steps中记录所有思考，行动，行动参数和观察，上下文要放到模型中
        context=''
        for step in steps:
            context+=step

        #准备提示词
        prompt=f"""
        你是一个使用ReAct范式的智能代理，必须严格按以下格式输出：
                    【输出格式（必须一字不差的遵守）】
                    Thought: <你的思考过程>
                    Action: <只能从 ['get_current_date', 'userplan', 'get_weather', 'check_ticket'] 中选择，或在确定答案后填写 Final Answer>
                    Action Input: <如果Action是动作名称，则填写该工具的输入参数，参数以json格式返回；如果Action是Final Answer，则填写最终答案>
    
                    当前上下文：
                    {context}
                    问题：{question}
    
                   【工具说明】
                    - get_current_date
                      作用：获取当前日期
                      传入参数：无
                      返回结果：日期，如12月1日
                 
                    - get_weather
                      作用：获取用户所在地的天气信息
                      传入参数：城市名称
                      返回结果：北京的天气信息是：晴天，温度25度
                    - check_ticket
                      作用：获取车票信息
                      传入参数：出发地、目的地、日期
                      返回结果：2026年10月11日，从出发地到目的地的车票信息是有2趟，具体信息如下：\n1. 车次：G1234，时间：09:00-12:00，价格：120元\n2. 车次：G5678，时间：14:00-17:00，价格：150元
    
                   【正确示例】
                    - 示例1（调用工具）：
                      Thought: 要查询车票信息需要首先获取当前日期，才能针对性查询车票信息。
                      Action: get_current_date
                      Action Input: ''
                
                    - 示例2（输出最终答案）：
                      Thought: 已通过查询得知出发地、目的地和日期，目前的车票信息是，可以给出最终答案。
                      Action: Final Answer
                      Action Input: 2026年10月11日，从北京到上海的车票信息是有2趟
                    
"""

        modelresult = call_qwen(prompt)
        thought,action,action_input=parse_model_result(modelresult)
        print(f'解析后的结果是：\nThought：{thought}\nAction：{action}\nAction Input：{action_input} ')


        #有三个方面进行判断
        if not thought or not action:
            print('模型结果有误，解析失败')
            continue
        steps.append(f'Thought: {thought}')
        steps.append(f'Action: {action}')


        if action=='Final Answer':
            print('任务完成，模型给出最终答案：', action_input)
            return action_input

        if action not in Tools:
            result=f'模型调用的工具不存在,{action}有误'
        print(f'调用工具{action}，参数{action_input}')
        if action =='get_current_date':
            result=Tools[action]()
        # elif action =='userplan':
        #     result=Tools[action](action_input)
        elif action =='get_weather':
            result=Tools[action](action_input)
        else:
            result=Tools[action](action_input)

        steps.append(f'Action input: {action_input}')
        steps.append(f'Observation: {result}')



#要解析模型结果
def parse_model_result(result):
    thought=''
    action=''
    action_input=''
    lines=result.split('\n')

    for line in lines:
        if line.startswith('Thought:'):
            thought=line.replace('Thought:',"").strip()
        elif line.startswith('Action:'):
            action=line.split('Action:')[1].strip()
        elif line.startswith('Action Input:'):
            action_input=line.replace('Action Input:',"").strip()
    return thought,action,action_input

if __name__ == "__main__":
    question = "明天从西藏到拉萨的车票信息是多少？"
    result = react(question)
    print("最终答案：", result)
    # a=check_ticket('{"出发地": "南京", "目的地": "武汉", "日期": "2026-12-18"}')
    # print(a)
