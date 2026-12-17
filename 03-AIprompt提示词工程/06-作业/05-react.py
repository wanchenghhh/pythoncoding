"""
2. 实现ReAct智能体（酒店查询），需要提供工具【选练】
  1. 获取当前日期（如用户未指定日期，则通过这个函数获取当天日期，用于支撑用户提到的明天、后天等信息）
  2. 获取用户所在地（如用户未提供目的地，则用这个函数获取城市作为目的地）
  3. 查询酒店客房（传入目的地、日期）返回客房信息（内容随意编造即可）
"""

from openai import OpenAI
from datetime import datetime
# 得到客户端
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


def get_current_date():
    return datetime.now().strftime("%Y-%m-%d")

def get_loction():
    return '北京'
import json
def query_hotel(news):
    dic = json.loads(news)
    # dic=eval(news)

    destination = dic['destination']
    date = dic['date']

    hotel_info=f'{destination}在{date}日期的酒店情况bulabula'
    return hotel_info
Tools={
    "get_current_date":get_current_date,
    "get_loction":get_loction,
    "query_hotel":query_hotel
}



#呼叫大模型
def call_qwen(prompt):
    response =client.chat.completions.create(
        model='qwen4-max',
        messages=[{"role": "user", "content": prompt}],
        stream=False
    )
    return response.choices[0].message.content

#react函数
def react(question):
    print(f'用户的问题是{question}')
    print("react流程开始了")

    steps=[]
    for i in range(1,6):
        print(f'第{i}轮推理开始')

        context=""
        for step in steps:
            context+=step

        #准备提示词
        prompt = f"""
            你是一个使用ReAct范式的智能代理，必须严格按以下格式输出：
                    【输出格式（必须一字不差的遵守）】
                    Thought: <你的思考过程>
                    Action: <只能从 ['get_current_date', 'get_loction', 'query_hotel'] 中选择，或在确定答案后填写 Final Answer>
                    Action Input: <如果Action是动作名称，则填写该工具的输入参数，参数以json格式返回；如果Action是Final Answer，则填写最终答案>

                    当前上下文：
                    {context}
                    问题：{question}
    
                   【工具说明】
                    - get_current_date
                      作用：获取当前日期
                      传入参数：无
                      返回结果：日期，如12月1日
                 
                    - get_location
                      作用：获取用户所在地
                      传入参数：无
                      返回结果：所在地，如北京
                    - query_hotel
                      作用：获取客房信息
                      传入参数：目的地、日期，如destination:北京,date:12月1日
                      返回结果：2026年11月1日，北京的某酒店客房还有2间
    
                   【正确示例】
                    - 示例1（调用工具）：
                      Thought: 要查询客房信息需要首先获取当前日期，才能针对性查询酒店信息。
                      Action: get_current_date
                      Action Input: ''
                
                    - 示例2（输出最终答案）：
                      Thought: 已通过查询得知目的地和日期，目前的客房信息是2间，可以给出最终答案。
                      Action: Final Answer
                      Action Input: 2026年11月1日，北京的某酒店客房还有2间
                    
"""

        model_result= call_qwen(prompt)
        thought,action,action_input=pars_model_result(model_result)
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
        elif action =='get_loction':
            result=Tools[action]()
        else:
            result=Tools[action](action_input)

        steps.append(f'Action input: {action_input}')
        steps.append(f'Observation: {result}')




#定义解析函数
def pars_model_result(result):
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
    question = "明天西藏酒店的房间是多少？"
    result = react(question)
    print("最终答案：", result)




