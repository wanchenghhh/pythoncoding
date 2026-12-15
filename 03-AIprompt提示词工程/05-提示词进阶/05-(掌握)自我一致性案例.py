"""
  自我一致性案例

"""
from openai import OpenAI
client = OpenAI(
    # 选择阿里的地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 调用大模型这件事 设计成一个函数
def call_qwen(prompt):
    response = client.chat.completions.create(
        model="qwen4-max",
        messages=[
            {"role": "user", "content": prompt}
        ],
        stream=False
    )
    return response.choices[0].message.content
"""
  实现自我一致性  
     第一步 作为一个数学专家 用3种方式 推理问题！！
       输出 基于问题 三种思路  [思路1,思路2,思路3]  
     第二步  基于3种思路,实现答案 
        [答案1,答案2,答案3]
     第三步  投票选择最佳答案
"""
question = """
     一个笼子里关了若干只鸡和兔子。从上面数，共有 35 个头；从下面数，共有 94 只脚。问鸡和兔各有多少只？
"""
step1_prompt=f"""
   你是一个数据专家,请使用三种不同的方式来推理这个问题，只需要给出推理的思路，不需要解答，思路要求简洁明了,并且有效合理。
   输出格式:['思路1','思路2','思路3']
   问题是:{question}
"""
# 基于数学专家完成第一步
solution_list = call_qwen(step1_prompt)
print(f'step1--->{solution_list}')

# 步骤2 基于3种思路,实现答案
step2_prompt=f"""
   你是一个数学专家,请根据如下三种思路,来解决这个问题，只要输出答案，不要推理过程。
   思路:
      {solution_list}
   问题是:
       {question}
   输出格式:['答案1','答案2','答案3']
"""
# eval将字符串数据转换为指定的类型 按照格式 如果[1,1,1]转换为列表   12 转换为 int  12.3 转换为 float
answer_list = eval(call_qwen(step2_prompt))

print(f'step2--->{answer_list}')

# step3 实现民主投票选择最佳答案
step3_prompt=f"""
   你是一个公正的投票专家,请根据用户输入的list格式的多个答案,来选择最佳答案，哪个答案出现次数最多，就是那个答案，不要推理过程。
   用户输入的答案列表:
      {answer_list}
   用户的问题:
      {question}
"""
best_answer = call_qwen(step3_prompt)
print(f'step3--->{best_answer}')

