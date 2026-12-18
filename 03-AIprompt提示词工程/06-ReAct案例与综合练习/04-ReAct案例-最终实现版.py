"""
   案例: 基于ReAct实现智能对话系统 主要来回答关于节假日的问题。

   步骤1
     引入模块
     定义函数
     函数测试
   步骤2
     实现大模型交互函数
     设计ReAct范式提示词
"""
# 导包
from openai import OpenAI
from datetime import datetime

# 得到客户端
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


# 定义函数
# 获取当前月份
def get_current_month():
    # 获取当前时间的月份
    return f'{datetime.now().month}月'


# 根据月份查询节假日
def search_holidays(month):
    # 准备一个 月份 与之对应的节假日
    holidays = {
        "1月": ["元旦：1月1日"],
        "2月": ["春节：2月15日-2月23日"],
        "3月": [],
        "4月": ["清明节：4月4日-6日"],
        "5月": ["劳动节：5月1日-5日", "端午节：5月19日-5月21日"],
        "6月": [],
        "7月": [],
        "8月": [],
        "9月": ["中秋节：9月25日-27日"],
        "10月": ["国庆节：10月1日-7日"],
        "11月": [],
        "12月": ["教员生辰:12月26日", '冬至:12月22日']
    }  # 键是字符串 值是列表
    holiday_list = holidays.get(month)
    if holiday_list:  # 查询的列表有内容  当前月份有法定节假日
        return f'2026年{month}月有以下法定节假日:\n' + "\n".join(holiday_list)
    else:  # 没查到 或者 没有节假日
        return f'2026年{month}月有没有法定节假日。'


# 设置工具函数白名单
TOOLS = {
    "get_current_month": get_current_month,
    "search_holidays": search_holidays
}


# 实现大模型交互函数
def call_qwen(prompt):
    # 调用模型得到回答
    result = client.chat.completions.create(
        model="qwen4-max",
        messages=[{"role": "user", "content": prompt}]
    )
    # 返回模型的回答
    return result.choices[0].message.content


# 实现react核心操作
def react(question):  # 参数 用户的问题
    """
    实现react核心操作
       1:设计提示词！！
       2：调用模型得到回答
         -- 得到最终答案 不继续
         -- 达到最大步数 不继续
         -- 思考之后 还需要调用外部工具 -- 继续
       3：返回模型的回答
    :return:
    """
    print(f'用户问题: {question}')
    print(f'开始ReAct流程...')
    steps = []  # 用于存储每一步的react过程 思考 行动 观察 这些步

    for i in range(1, 6):  # 最大5步 i每一步的循环变量
        print(f'第{i}次调用模型~')
        # 用来记录思考行动观察的上下文
        context = ''
        for step in steps:
            context += step + '\n'
        # 准备基础提示词--符合ReAct范式 提示词
        prompt = f"""
                    你是一个使用ReAct范式的智能代理，必须严格按以下格式输出：
                    【输出格式（必须一字不差的遵守）】
                    Thought: <你的思考过程>
                    Action: <只能从 ['get_current_month', 'search_holidays'] 中选择，或在确定答案后填写 Final Answer>
                    Action Input: <如果Action是动作名称，则填写该工具的输入参数；如果Action是Final Answer，则填写最终答案>

                    当前上下文：
                    {context}
                    问题：{question}

                   【工具说明】
                    - get_current_month
                      作用：获取月份
                      传入参数：无
                      返回结果：月份，如12月
                    - search_holidays
                      作用：查询节假日
                      传入参数：月份，如1月
                      返回结果：节假日信息，如 1月3日~1月9日 春节

                   【正确示例】
                    - 示例1（调用工具）：
                      Thought: 要回答本月有哪些法定假日，首先需要获取当前月份，才能针对性查询假期。
                      Action: get_current_month
                      Action Input: ''
                    - 示例2（输出最终答案）：
                      Thought: 已通过查询得知当前月份是2026年10月，该月的法定假日是10月1日-7日（国庆节），可以给出最终答案。
                      Action: Final Answer
                      Action Input: 2026年10月的法定节假日是国庆节，放假时间为10月1日至7日
                """
        # 打印提示词--一会儿删掉
        # print(f"\n-----提示词-----{prompt}\n-----提示词-----\n\n")
        # 调用模型得到回答
        model_resulu = call_qwen(prompt)
        # print(f'模型返回的结果:\n {model_resulu}')
        # 解析模型结果
        thought, action, action_input = parse_model_result(model_resulu)
        print(f'解析后的结果:\n Thought: {thought}\n Action: {action}\n Action Input: {action_input}')

        # 根据模型返回的结果 来决定要不要继续循环调用模型  同时还要记录上下文信息
        # 健壮性判断  就是
        if not thought or not action:
            print('模型返回的结果格式有误,解析失败！')
            continue  # 这次失败了 再来一次

        # 记录步数 -- 记录 思考  和 行动
        steps.append(f'Thought: {thought}')
        steps.append(f'Action: {action}')

        # 模型如果确定了最终答案 就直接返回 最终答案
        if action == 'Final Answer':
            print(f'任务完成了,最终答案是: {action_input}')
            return action_input
        # 否则 继续调用模型
        # 没有 return 中间步骤！！ 调用工具
        if action in TOOLS:  # 判断 要调用工具函数 是否在白名单中
            # 调用工具函数
            print(f'调用工具函数: {action}  参数: {action_input}')
            # 判断调用哪一个
            if action == 'get_current_month':  # 获取当前月份
                result = TOOLS[action]()  # 执行函数
            else:
                result = TOOLS[action](action_input)

        else:
            # 默认没有按照预先设定的工具函数执行 这是一个无效操作！！
            result = f'无效的动作(函数){action}'

        # 完善步骤 记录 行动参数 和 观察结果
        steps.append(f'Action Input: {action_input}')
        steps.append(f'Observation: {result}')  # 记录观察结果 交给下个模型思考


"""
需求: 解析模型结果 
    Thought: 要回答上个月有哪些法定节假日，需要先知道当前是几月，才能推算出上个月并查询该月的节假日信息。
    Action: get_current_month
    Action Input: ''
将模型中的 思考 行动(函数) 行动参数(函数参数) 解析出来   
 返回三个数据 thought action action_input   
"""


def parse_model_result(result):
    """
    解析模型结果  得到 thought action action_input 三个数据
    :param result: 模型返回的结果数据
    :return:
    """
    though = ''
    action = ''
    action_input = ''
    # 解析模型结果
    lines = result.split('\n')  # 按行分割
    for line in lines:  # 遍历每一行
        if line.startswith('Thought:'):  # 判断当前是不是思考行
            # though = line.split('Thought: ')[1].strip()
            though = line.replace('Thought: ', '').strip()  # 解析思考数据
        elif line.startswith('Action:'):  # 判断当前是不是动作行
            action = line.split('Action: ')[1].strip()  # 解析动作数据
        elif line.startswith('Action Input:'):  # 判断当前是不是动作参数行
            action_input = line.split('Action Input: ')[1].strip()  # 解析动作参数数据

    return though, action, action_input


if __name__ == "__main__":
    # 测试
    react('本月有哪些法定节假日？')
