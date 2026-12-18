"""
   案例: 基于ReAct实现智能对话系统 主要来回答关于节假日的问题。

   步骤1
     引入模块
     定义函数
     函数测试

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
        "12月": ["生辰:12月26日",'冬至:12月22日']
    }# 键是字符串 值是列表
    holiday_list = holidays.get(month)
    if holiday_list: # 查询的列表有内容  当前月份有法定节假日
        return f'2026年{month}月有以下法定节假日:\n'+"\n".join(holiday_list)
    else: # 没查到 或者 没有节假日
        return f'2026年{month}月有没有法定节假日。'
# 设置工具函数白名单
TOOLS = {
    "get_current_month": get_current_month,
    "search_holidays" : search_holidays
}

if __name__ == "__main__":
    # 测试
    month = TOOLS["get_current_month"]()
    #查 节假日
    print(TOOLS["search_holidays"](month))