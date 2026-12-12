import random
import numpy as np  # 数据计算功能
import pandas as pd # 数据处理和分析
import matplotlib.pyplot as plt #将处理好的数据进行图表展示

#模拟数据  2026 某公司 每个月销售额的情况
# np生成数据
#  最终形成一张折线图  x 轴 月份  y轴 销售额
month = np.arange(1,13,1) #生成1-12 数字表达月份
sales = np.array([random.randint(0,500) for i in month])
               # 生成12个随机数 表达12个月的销售额  每个月销售额是0-500之间的
# 转换成 pandas里面的 DataFrame
df = pd.DataFrame({'月份':month,'销售额':sales})
print(df)

# 转换成图形了  折线图 plt.plot(x,y) 柱状图 plt.bar() 饼状图 plt.pie()
plt.plot(df['月份'],df['销售额'])
plt.show()
