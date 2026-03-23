"""
房产投资管理系统 (Property Investment Management System)
作者 (Author): [时玮晗]
学号 (Student ID): [D23090600671]
创建日期 (Created Date): 2025年1月14日
最后修改日期 (Last Modified): 2025年1月17日

程序描述 (Description):
本程序实现了一个房产投资管理系统，用于分析和可视化墨尔本地区的房产数据。
主要功能包括：
1. 数据导入：从CSV文件中读取房产信息
2. 货币转换：支持多种货币之间的价格转换
3. 统计分析：提供房产特征（卧室、浴室、停车位）的统计信息
4. 土地分析：计算特定区域的平均土地面积
5. 可视化功能：
   - 生成房产价值分布直方图
   - 生成年度销售趋势图
6. 价格查询：使用高效算法查找特定价格的房产

技术特点：
使用Pandas进行数据处理
使用Matplotlib进行数据可视化
实现了递归二分查找算法
包含完整的错误处理机制
提供用户友好的命令行界面

使用说明：
运行main.py文件即可启动程序，按照菜单提示进行操作。
所有生成的图表都会自动保存到本地文件。
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from analyzer import SimpleDataAnalyser
from visualizer import DataVisualiser
from investor import Investor


# main.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from analyzer import SimpleDataAnalyser
from visualizer import DataVisualiser
from investor import Investor


def main():
    # Create instances of our main classes
    analyzer = SimpleDataAnalyser()
    visualizer = DataVisualiser()
    investor = Investor(analyzer, visualizer)
    
    # Start the main program loop
    investor.run()

if __name__ == "__main__":
    main()

# Test cases (as required in section 4)
"""
# Test case for extract_property_info
analyzer = SimpleDataAnalyser()
df = analyzer.extract_property_info("property_information.csv")
assert len(df) > 0, "Data frame should not be empty"

# Test case for currency_exchange
exchange_rate = 0.66  # USD rate
prices_usd = analyzer.currency_exchange(df, exchange_rate)
assert len(prices_usd) == len(df), "Converted prices array should match dataframe length"

# Test case for suburb_summary
analyzer.suburb_summary(df, "Melbourne")
analyzer.suburb_summary(df, "all")

# Test case for avg_land_size
avg_size = analyzer.avg_land_size(df, "Melbourne")
assert isinstance(avg_size, (float, type(None))), "Average land size should be float or None"

# Test case for property value distribution
visualizer.prop_val_distribution(df, "Melbourne", "USD")
visualizer.prop_val_distribution(df, "all", "AUD")

# Test case for sales trend
visualizer.sales_trend(df)

# Test case for locate_price
result = analyzer.locate_price(1000000, df, "Melbourne")
assert isinstance(result, bool), "locate_price should return boolean"
"""
