import numpy as np  # 数据计算功能
import pandas as pd # 数据处理和分析
import matplotlib.pyplot as plt #将处理好的数据进行图表展示
# 新版本需要单独设置 作为窗口出现
import matplotlib
matplotlib.use('TkAgg')
# 注意:中文显示需要额外设置字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取文件
df = pd.read_csv('../02-pandas/1960-2019全球GDP数据.csv',encoding='gbk')
print(df.head(3))
print(df.shape)
# 完成数据清洗
df = df.dropna()
print(df.shape)
# 获取 中国的GDP数据
ch_gdp = df[df['country'] == '中国']
us_gdp = df.query('country == "美国"')
jp_gdp = df.query('country == "日本"')
all_gdp = df.query('country in ["中国","美国","日本"]')
print(ch_gdp.head(3))

# 数据可视化
plt.title('1960-2019 中国、美国、日本GDP变化趋势')
# 中国GDP变化趋势 x 年份 y GDP
plt.plot(ch_gdp['year'],ch_gdp['GDP'],label='中国',color='red')
plt.plot(us_gdp['year'],us_gdp['GDP'],label='美国',color='green')
plt.plot(jp_gdp['year'],jp_gdp['GDP'],label='日本',color='blue')

# 显示图例
plt.legend()
# 网格
plt.grid()
plt.show()
