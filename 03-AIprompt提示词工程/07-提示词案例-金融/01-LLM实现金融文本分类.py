"""

  采用少样本方式来实现金融文本分类.
"""
# 1:准备样本数据
# 1.所有类别以及每个类别下的样例
class_examples = {
    '新闻报道': '今日，股市经历了一轮震荡，受到宏观经济数据和全球贸易紧张局势的影响。投资者密切关注美联储可能的政策调整，以适应市场的不确定性。',
    '财务报告': '本公司年度财务报告显示，去年公司实现了稳步增长的盈利，同时资产负债表呈现强劲的状况。经济环境的稳定和管理层的有效战略执行为公司的健康发展奠定了基础。',
    '公司公告': '本公司高兴地宣布成功完成最新一轮并购交易，收购了一家在人工智能领域领先的公司。这一战略举措将有助于扩大我们的业务领域，提高市场竞争力',
    '分析师报告': '最新的行业分析报告指出，科技公司的创新将成为未来增长的主要推动力。云计算、人工智能和数字化转型被认为是引领行业发展的关键因素，投资者应关注这些趋势'}

# 2:处理的数据
sentences = [
    "今日，央行发布公告宣布降低利率，以刺激经济增长。这一降息举措将影响贷款利率，并在未来几个季度内对金融市场产生影响。",
    "ABC公司今日发布公告称，已成功完成对XYZ公司股权的收购交易。本次交易是ABC公司在扩大业务范围、加强市场竞争力方面的重要举措。据悉，此次收购将进一步巩固ABC公司在行业中的地位，并为未来业务发展提供更广阔的发展空间。详情请见公司官方网站公告栏",
    "公司资产负债表显示，公司偿债能力强劲，现金流充足，为未来投资和扩张提供了坚实的财务基础。",
    "最新的分析报告指出，可再生能源行业预计将在未来几年经历持续增长，投资者应该关注这一领域的投资机会",
    "有材料指出,最近关于彩礼的政策调整,可能会对彩礼行业产生影响。"
]
# 3： 导包 创建客户端
from openai import OpenAI
client = OpenAI(
    # 阿里百炼平台
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

#  将字典转换成列表 本意 取出所有类别名称--所有的键
#class_list = list(class_examples.keys())
class_list = list(class_examples)#['新闻报道', '财务报告', '公司公告', '分析师报告']

# 4： 构建提示词
system_prompt=(f"你是一个专业的金融文本分类专家,需要对输入的金融领域文本进行分析,"
               f"将类型归纳到{class_list},对于不在这四类中的数据,输出'不清楚的类型'。"
               f"以下是几个金融文本示例:")
# 准备一个 messages数组  第一元素就是系统是提示
messages = [{"role": "system", "content": system_prompt}]
# 后面的元素要拼接到 messages数组中
#  后面的内容 class_examples中的每个元素都要拼接到 messages数组中
for k,v in class_examples.items():
    # 每个类别下的样例都要拼接到 messages数组中
    messages.append({"role": "user", "content": v}) # 今日股市。。。。
    messages.append({"role": "assistant", "content": k})# 新闻报道

# 5 调用大模型 调用几次 由 待处理文本决定
for sentence in sentences:
   print(f'待处理文本:{sentence}')
   # 待处理文本 就是 用户的新的提示词信息
  # messages.append({"role": "user", "content": f'用户的提问:{sentence}'})
   #  每次都只加新的提问信息
   current_messages = messages + [{"role": "user", "content": f'用户的提问:{sentence}'}]
   result = client.chat.completions.create(
        model="qwen4-max",
        messages=current_messages,
        stream=False
    )
   print(result.choices[0].message.content)

