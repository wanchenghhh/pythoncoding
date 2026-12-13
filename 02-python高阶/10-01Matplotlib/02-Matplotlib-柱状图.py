import random
import numpy as np   # 数据计算的功能
import pandas as pd # 数据处理和分析
import matplotlib.pyplot as plt  #将处理好的数据进行图标展示
# 注意:新版本需要指定 matplotlib 使用 TkAgg 作为图形后端来渲染和显示图表
import matplotlib
matplotlib.use('TkAgg')
# 注意:中文显示需要额外设置字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 模拟个数据  公司 每个月份销量 情况  x 月份 y 销量
month=np.array([i for i in range(1,13)])  # 生成1-12月份数字
sales=np.array([random.randint(0,500) for i in month]) # 生成12个 随机 0-500 销量
# 将数据放到二维表中
df = pd.DataFrame({'月份':month,'销量':sales})
print(df)

# 画图
plt.figure(figsize=(10,8))
plt.bar(df['月份'],df['销量'],
         color='red',label='销量')
# 标题
plt.title('2025年销售折线图')

plt.xticks(month)#x轴刻度
# 添加x轴  添加y轴
plt.xlabel('月份')
plt.ylabel('销量')

# 显示图例
plt.legend()
# 图形
plt.show()