# 三者的典型工作流程
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# 注意:新版本需要指定 matplotlib 使用 TkAgg 作为图形后端来渲染和显示图表
import matplotlib
matplotlib.use('TkAgg')


# NumPy：数据生成和处理
data = np.random.randn(100, 3)
print(data)

# Pandas：数据整理和分析
df = pd.DataFrame(data, columns=['A', 'B', 'C'])
summary = df.describe()

# Matplotlib：数据可视化
df.plot(kind='hist', alpha=0.5)
plt.show()