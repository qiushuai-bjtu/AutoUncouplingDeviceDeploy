# 初始参数输入
import math

import numpy as np
import pandas as pd

# 线路纵断面数据，可以添加或调整，但必须保证任意两个坡段之间拥有竖曲线，k为线路构造精度，这里选取的是0.01m
data_lines = np.array(pd.read_excel('data/data_Lines.xlsx', na_values="+9999,9"))
s = np.array(data_lines[:, 0])
i = np.array(data_lines[:, 1])
R = np.array(data_lines[0:np.size(s) - 1, 2])
k = 0.01

# 待解列车数据，也可根据实际情况进行调整
# 其中，car_L，car_B，car_H为车辆的长宽高，Q为车重，car_l为车辆定距，car_gamma为车辆回转质量系数，n为列车解体计划
data_car = np.array(pd.read_excel('data/data_Rolling Stock.xlsx', na_values="+9999,9"))
car_L = np.array(data_car[:, 1]) / 1000
car_B = np.array(data_car[:, 2]) / 1000
car_H = np.array(data_car[:, 3]) / 1000
Q = np.array(data_car[:, 4])
car_l = np.array(data_car[:, 5]) / 1000
car_gamma = 0.42 * 4 / Q
C35 = np.array(data_car[:, 6])

# 确定列车车组分类情况，确定每个车组内有多少个车，并将其作为列车解体计划输入到程序中，确定车组走行过程
# 可在数据集中的RSs.No.修改车组分组，根据修改原则，车组需要一直连续，也就是递增，因此，还需要加一个结束语句
n_temp = list(data_car[:, 7])
# 构造检验数据d_n，确保车组分类是按照0 or 1递增的。
# 开始检验数据是否满足实际要求
n_false = 0
n_bool = True
for j in range(len(n_temp) - 1):
    d_n = n_temp[j + 1] - n_temp[j]
    if d_n != 0 and d_n != 1:
        n_false = n_false + 1
        n_bool = False

if n_bool:
    print("列车解体计划符合实际要求，程序可正常运行")
    num_cars = max(n_temp)
    n = np.zeros(num_cars)
    for j in range(num_cars):
        n[j] = n_temp.count(j + 1)
    n = np.array(n, dtype=int)
else:
    print(f"经检测该列车解体计划中共有：{n_false} 辆车车组编号不符合实际要求，请修改后重新运行")

# 计算风阻力，可调整其中相应参数
# 其中，v0为风速，v1为车速，t为气温，beta为车速和风速方向夹角，v为车相对空气速度，alpha为相对速度方向，r为空气密度，
# C35为夹角为夹角为35度时的风阻力系数，比风速和车速夹角略小，S为受风面积（平面），Fw为风阻力，fw为风阻力和车重比值，
v0 = 7
v1 = 2.5
t = 20
beta = (325 - 180) * math.pi / 180
v = math.sqrt(v1 ** 2 + v0 ** 2 + 2 * v1 * v0 * math.cos(beta))
alpha = (v0 / v) * math.sin(beta)
math.asin(alpha) + 0.5 * math.pi
r = 1.205

S = np.zeros(np.size(car_L))
for j in range(0, np.size(car_L)):
    S[j] = car_B[j] * car_H[j] * abs(math.cos(alpha)) + car_L[j] * car_H[j] * abs(math.sin(alpha))

Fw = np.zeros(np.size(car_L))
for j in range(0, np.size(car_L)):
    Fw[j] = 0.5 * C35[j] * r * (v ** 2) * S[j] * math.cos(alpha)
fw = Fw / (Q * 9.8)

# F_b为基本阻力平均值与车重比值，delta_b 为基本阻力离散差，kb为难中易行车的情况，fb为基本阻力与车重比值。

F_b = 2.439 + (0.00008 * Q - 0.01743) * t - 0.015 * Q + 0.00017 * (t ** 2) + 0.1 * v + 0.39
delta_b = 0.602 - (0.0012 + 0.00002 * Q) * t - 0.003 * Q + 0.00002 * (t ** 2)
kb = np.array(np.array(data_car[:, 9]))
fb = F_b + kb * delta_b
