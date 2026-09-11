import warnings
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore')
plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC']
plt.rcParams['axes.unicode_minus'] = False

import time
# 导入子程序
import data, iicar, force, cars_acc, hook

start_time = time.perf_counter()

# 执行子程序
# 每个环节都会绘制图像，需要手动关闭继续程序，或者也可以选择注释掉子程序中的绘图部分代码

# data用于输入基本参数，现在使用的是直接赋值法，后面可根据实际情况调整为从表格中读取，这样修改和编辑都更容易一些
data
# iicar用于计算每个车辆和线路的耦合情况，该子程序对输入的线路和待解车组数据进行处理，输出待解车列中每个车辆和线路的耦合结果
# 用于处理不同轴距车辆加速过程不同的情况
iicar
# force 用于计算车辆在走行过程中由于空气阻力和基本阻力带来的合外力，当前没有考虑道岔阻力，后续可以考虑
force
# cars_acc 用于计算车组加速度、绘制车钩运动轨迹等内容
cars_acc
# hook 用于计算车钩的运动位置和里程之间的关系
hook

end_time = time.perf_counter()
execution_time = end_time - start_time
print(f"代码执行时间：{execution_time} 秒")
