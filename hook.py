# 现在绘制待解车钩的运动速度曲线
import numpy as np
from matplotlib import pyplot as plt
from cars_acc import position_hook, cars_a, cars_Gamma
from data import n, car_L


# 要分成两部分：第一部分是未越过脱钩点之前；第二部分是越过提钩点之后。
# 当车钩越过提钩点之后，一个待解车钩分成前半部分和后半部分，后半部分仍然保持匀速运动状态，直至下一个车钩也越过提钩点
# 因此，先绘制所有车钩未越过脱钩点之前的速度曲线，以第一个待解车钩的位置作为起始点
fig, ax = plt.subplots(figsize=(15, 10))
position_hook0 = np.zeros(len(position_hook))
t_hook = np.zeros(len(position_hook))
cars_L = np.zeros(len(position_hook))
v_p = 2
for j in range(len(n)):
    # 先确定待解车钩坐标 即：position_hook，接下来确定各个车钩的起始点坐标
    if j < len(n) - 1:
        # 车组内车辆编号，min为计算车组内第一个车的编号，max为下一个计算车组内第一个车的编号
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n[:j + 1])
    else:
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n) - 1

    position_hook0[j] = 0 - sum(car_L[: pNo_cars_max])

    cars_L[j] = sum(car_L[pNo_cars_min: pNo_cars_max])

    # print(pNo_cars_min,pNo_cars_max,position_hook0[j])

    # 先绘制初始点坐标

    # 再绘制脱钩点坐标，计算脱钩时间
    t_hook[j] = (position_hook[j] - position_hook0[j]) / v_p

    if j != len(n) - 1:
        ax.scatter(0, position_hook0[j], s=50, facecolors='none', edgecolors='red', linewidths=1)
        ax.scatter(t_hook[j], position_hook[j], s=50, facecolors='none', edgecolors='blue', linewidths=1)

        ax.plot([0, t_hook[j]], [position_hook0[j], position_hook[j]], color='g', linestyle='--')

    # 绘制车组前车钩的运动状态

    # 车组前车钩的运动状态与后车组的运动状态是相同的
    # 最主要的问题是，在这个代码中，并没有针对机车的速度曲线输入进行处理和绘制，看后续是否需要增加这部分内容，以适应后续优化结果的展示。
ax.scatter(0, position_hook0[len(n) - 1], s=50, facecolors='none', edgecolors='red', linewidths=1,
           label='车钩初始位置点')
ax.scatter(t_hook[len(n) - 1], position_hook[len(n) - 1], s=50, facecolors='none', edgecolors='blue', linewidths=1,
           label='车钩分离点')


# 接下来绘制车组越过脱钩点之后的曲线
for j in range(len(n)):
    # 先计算速度
    v = np.zeros(len(cars_a[j]))
    v[0] = 2
    dt = np.zeros(len(cars_a[j]))
    t = np.zeros(len(cars_a[j]))
    ds = np.zeros(len(cars_a[j]))
    s = np.zeros(len(cars_a[j]))
    s[0] = position_hook0[j]

    ank = max(max(np.where(abs(cars_a[j]) < 0.01)))

    for p in range(len(cars_a[j]) - ank):
        dt[p] = 0.01 / v[p]
        if p != len(cars_a[j]) - ank - 1:
            v[p + 1] = v[p] + (cars_a[j][int(p + 1 + ank)] * 9.8 / (1 + cars_Gamma[j]) / 1000) * dt[p]

        t[p] = t[p-1] + dt[p]
        ds[p] = v[p] * dt[p]
        s[p] = s[p-1] + ds[p]
    v0 = [x for x in v if x != 0]
    t0 = t[:len(v0)] + t_hook[j]
    s0 = s[:len(v0)] + position_hook[j]
    ax.plot(t0, s0, color='r', linestyle='--')
    if j != 0 and j != len(n):
        s1 = s0 + cars_L[j]
        ax.scatter(t0[0], s1[0], s=50, facecolors='none', edgecolors='g', linewidths=2)
        ax.plot(t0, s1, color='b', linestyle='--')
        ax.plot([t_hook[j - 1], t0[0]], [position_hook[j - 1], s1[0]], color='b', linestyle='--')

s1 = s0 + cars_L[j]
ax.scatter(t0[0], s1[0], s=50, facecolors='none', edgecolors='g', linewidths=2, label='后半车钩开始加速运动的点')
ax.plot([0, t_hook[len(n) - 1]], [position_hook0[len(n) - 1], position_hook[len(n) - 1]], color='g', linestyle='--',
        label='车钩未分离前的运动过程')
ax.plot([t_hook[len(n) - 1 - 1], t0[0]], [position_hook[len(n) - 1 - 1], s1[0]], color='b', linestyle='--',
        label='车钩分离后前半个车钩的运动过程')
ax.plot([t_hook[len(n) - 1], t_hook[len(n) - 1] + 50 / v_p],
        [position_hook[len(n) - 1], position_hook[len(n) - 1] + 50], color='b', linestyle='--',
        label='车钩分离后后半个车钩的的运动过程')
ax.scatter(t_hook[len(n) - 1] + 50 / v_p, position_hook[len(n) - 1] + 50, s=50, facecolors='none', edgecolors='g',
           linewidths=2)

plt.legend(fontsize=14)

plt.show()
