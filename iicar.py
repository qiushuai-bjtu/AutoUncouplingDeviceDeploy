import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

from data import s, i, R, car_l, k, fw, fb, car_L
from iplot import iplot


# 这个子程序是用来计算和绘制车辆与线路纵断面耦合结果的

fig, ax = plt.subplots(figsize=(15, 10))
# 以每个车辆中心点作为参考值，因此，需要联合统计车辆在推送过程中，中心点坐标与第一辆车坐标的差值。
position_car = 0

# 这是构造二维数组的辅助参数
a = [[0], [0]]
car_s = [[0], [0]]

# 先将首个车辆的加速度构造出来，因为其车辆坐标不属于循环内的情况

[ii_car, ii_middle, sL_middle] = iplot(s, i, R, car_l[0], 0, k, 0, 0, 0, 1, 11.5)
a1 = -(ii_car + fw[0] * np.ones(np.size(ii_car)) + fb[0] * np.ones(np.size(ii_car)))
a1 = a1.tolist()
a.append(a1)

car_s1 = sL_middle
car_s1 = car_s1.tolist()
car_s.append(car_s1)

# 开始循环计算每个车辆合外力情况

for j in range(1, 50):
    position_car = position_car + 0.5 * (car_L[j - 1] + car_L[j])
    [ii_car, ii_middle, sL_middle] = iplot(s, i, R, car_l[j], position_car, k, j, 0, 0, 1, 11.5)

    # 把车组中每个车辆的加速度提取出来，制成一个二维数组
    a1 = - (ii_car + fw[j] * np.ones(np.size(ii_car)) + fb[j] * np.ones(np.size(ii_car)))
    a1 = a1.tolist()
    a.append(a1)

    # 把车组中每个车辆的里程提取出来，制成一个二维数组

    car_s1 = sL_middle + position_car
    car_s1 = car_s1.tolist()
    car_s.append(car_s1)
    # print(max(car_s1))
# 删除构建多维数组中的辅助参数
a.remove([0])
a.remove([0])

car_s.remove([0])
car_s.remove([0])

rect1 = Rectangle((90, 5), 300, 6, linewidth=1, edgecolor='b', facecolor='none')
ax.add_patch(rect1)

rect2 = Rectangle((760, -3), 200, 6, linewidth=1, edgecolor='b', facecolor='none')
ax.add_patch(rect2)

plt.show()