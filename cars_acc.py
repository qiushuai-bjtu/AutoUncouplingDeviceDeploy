import numpy as np
from matplotlib import pyplot as plt
from data import n, car_L, Q, k, car_gamma
from force import a, car_s
from matplotlib.patches import Rectangle


# 处理车组加速度
a = np.array(a, dtype=object)
a1 = np.array(a, dtype=object)
max_len = np.zeros(np.size(n))
min_position = np.zeros(np.size(n))
max_position = np.zeros(np.size(n))
Qs = np.zeros(np.size(n))
Car_s = np.zeros(np.size(n))
cars_Gamma = np.zeros(np.size(n))
cars_a = [[0], [0]]

for i in range(len(n)):
    # 找到最长的数组长度
    # cars_min, cars_max 为车组切片，确定小车组的首尾两辆车在列车中的编号
    cars_min = int(sum(n[:i]))
    cars_max = int(sum(n[:i + 1]))

    # print(cars_min,cars_max)

    # 计算车组总重
    Qs[i] = sum(Q[cars_min:cars_max])

    # 计算车组长度
    Car_s[i] = 1 + sum(car_L[cars_min:cars_max])

    for p in range(cars_min, cars_max):
        min_position[i] = min(min(car_s[cars_min]), min(car_s[p]))
        max_position[i] = max(max(car_s[cars_min]), max(car_s[p]))
        max_len[i] = max(max_len[i], len(a1[p]))
        # print(max_len[i])
    # 构造一个里程数组，长度就是最小距离和最大距离的之间的距离

    for p in range(cars_min, cars_max):
        # 对较短的数组进行补充，以最大值在最后进行补充
        cars_number = int((max_position[i] - min_position[i]) / k)
        # print(cars_number)
        # print(int(max_len[i] - len(a1[p])))
        a1[p] = np.pad(a1[p], (
        int(abs((min_position[i] - min(car_s[p])) / k)), int(abs((max_position[i] - max(car_s[p])) / k))), 'edge')
        a1[p] = a1[p][:cars_number]
    # 上述代码已经保证车组内的数据长度是相同的，但应该找到车组中最大的里程坐标和最小的里程坐标
    # 对数据切片，保证数据是一样长的，以其中最小的长度为准

    cars_a1 = a1[cars_min]
    cars_gamma1 = car_gamma[cars_min]

    for p in range(cars_min, cars_max):
        # print("a1的长度 %.2f,最长的数组：%.2f"%(len(a1[p]),max_len[i]))
        # 计算车组内每个车辆加速度乘以车组总重
        a2 = Q[p] * np.array(a1[p])
        cars_gamma1 = cars_gamma1 + Q[p] * car_gamma[p]
        cars_a1 = np.add(cars_a1, a2)

        # print(p+1)
    # print(max_len)
    # print(min_position,max_position)

    # 按照最大和最小数组的格式计算确定需要多长的变量

    # 计算车组加权加速度，并构建车组加权加速度集合
    cars_a1 = cars_a1 / Qs[i]
    cars_a.append(cars_a1)
    # 计算车组回转质量系数
    cars_Gamma[i] = cars_gamma1 / Qs[i]

# 删除构造多维数组的辅助参数
cars_a.remove([0])
cars_a.remove([0])

cars_a = np.array(cars_a, dtype=object)

# 绘制车组加速度图像
fig, ax = plt.subplots(figsize=(15, 10))
# 初始化第一个车组的里程坐标
position_cars = 0

# 车组长度为 Car_s，因此，需要计算车组相对第一个车组的里程坐标增量，也就是在第一个车组的里程坐标基础上
# 将下述值加上去：车组内首辆车和下一个车组内首辆车长度一半加上车组内其余车辆长度

# 绘制第一个车组的图像


for j in range(0, len(n)):
    if j < len(n) - 1:
        # 车组内车辆编号，min为计算车组内第一个车的编号，max为下一个计算车组内第一个车的编号
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n[:j + 1])
    else:
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n) - 1

    # 则车组增加后的坐标为：

    d_position_cars = 0.5 * (car_L[pNo_cars_min] + car_L[pNo_cars_max]) + sum(car_L[pNo_cars_min + 1:pNo_cars_max])
    position_cars = position_cars + d_position_cars
    # print(pNo_cars_min,pNo_cars_max,j,d_position_cars)

    # 绘制图像
    # 1、提取出来车组加权加速度cars_a[j]
    # 2、构造里程，因为是以第一辆车的中心点坐标为基准，所以，其坐标就是构造的提取出来的car_s[pNo_cars_min]，这两个数组的长度应该是一致的。
    # 如果不一致，则应按照相应的原则进行补全，补全方法为在原有里程的基础上增加或者删除相应的长度，删除则直接切片就可，增加则应按照精度k将数组添加到一致。
    # 在每次循环的时候，都要在原有基础上增加相应的坐标。

    # 现在要构造相应数量的数组，最好的办法就是补充

    less = len(cars_a[j]) - len(car_s[pNo_cars_min])

    cars_ss = np.arange(0, (len(car_s[pNo_cars_min]) + less) * k, k)

    cars_ss = cars_ss[:len(cars_a[j])]

    plt.plot(cars_ss + position_cars, cars_a[j] * 9.8 / (1 + cars_Gamma[j]) / 1000, linewidth='1')

    plt.text(120 + position_cars, (min(cars_a[j]) - 1) * 9.8 / 1000, str(j + 1), fontsize=14, color='black')

plt.xlabel("车组内第一辆车的行进里程/ m", fontsize=14)
plt.ylabel(r"加速度/ $m/s^2$", fontsize=14)

plt.show()



# 绘制提钩点坐标
# 绘制车组加速度图像
fig, ax = plt.subplots(figsize=(15, 10))

plt.xlabel("驼峰里程距离/ m", fontsize=14)
plt.ylabel(r"加速度/ $m/s^2$", fontsize=14)
# 初始化第一个车组的里程坐标
position_cars = 0

position_hook = np.zeros(np.size(n))
# 车组长度为 Car_s，因此，需要计算车组相对第一个车组的里程坐标增量，也就是在第一个车组的里程坐标基础上
# 将下述值加上去：车组内首辆车和下一个车组内首辆车长度一半加上车组内其余车辆长度

# 绘制第一个车组的图像

# 添加矩形框

rect = Rectangle((135, -0.1), 35, 0.2, linewidth=1, edgecolor='r', facecolor='none')
ax.add_patch(rect)

# 添加放大图
ax_inset = fig.add_axes([0.65, 0.65, 0.2, 0.2])
ax_inset.set_xlim(135, 170)
ax_inset.set_ylim(-0.1, 0.1)
ax_inset.set_title("待解车组受力平衡点")

for j in range(0, len(n)):
    if j < len(n) - 1:
        # 车组内车辆编号，min为计算车组内第一个车的编号，max为下一个计算车组内第一个车的编号
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n[:j + 1])
    else:
        pNo_cars_min = sum(n[:j])
        pNo_cars_max = sum(n) - 1
    # print(pNo_cars_min,pNo_cars_max,j)

    # 则车组增加后的坐标为：
    # position_cars = position_cars + 0.5*(car_L[pNo_cars_min] + car_L[pNo_cars_max]) + sum(car_L[pNo_cars_min+1:pNo_cars_max])

    # print(position_cars)

    # 计算车组回转质量系数

    # 绘制图像
    # 1、提取出来车组加权加速度cars_a[j]
    # 2、构造里程，因为是以第一辆车的中心点坐标为基准，所以，其坐标就是构造的提取出来的car_s[pNo_cars_min]，这两个数组的长度应该是一致的。
    # 如果不一致，则应按照相应的原则进行补全，补全方法为在原有里程的基础上增加或者删除相应的长度，删除则直接切片就可，增加则应按照精度k将数组添加到一致。
    # 在每次循环的时候，都要在原有基础上增加相应的坐标。

    # 现在要构造相应数量的数组，最好的办法就是补充

    less = len(cars_a[j]) - len(car_s[pNo_cars_min])

    cars_ss = np.arange(0, (len(car_s[pNo_cars_min]) + less) * k, k)

    cars_ss = cars_ss[:len(cars_a[j])]

    ank = max(max(np.where(abs(cars_a[j]) < 0.01)))
    # print(ank)

    position_hook[j] = cars_ss[ank] - sum(car_L[pNo_cars_min + 1:pNo_cars_max]) - 0.5 * (car_L[pNo_cars_min])
    # print(position_hook[j])
    # 但上述问题在于，参考标点都是车组的首辆车中心点位置，但待解车钩的位置需要在此基础上减去首辆车的长度和车组长度

    ax.plot(cars_ss + position_cars, cars_a[j] * 9.8 / (1 + cars_Gamma[j]) / 1000, linewidth='1')
    ax.scatter(cars_ss[ank] + position_cars, 0, s=50, facecolors='none', edgecolors='red', linewidths=1,
               label='圈起来的点')
    ax.scatter(position_hook[j], 0, s=50, facecolors='none', edgecolors='blue', linewidths=1, label='圈起来的点')

    ax_inset.plot(cars_ss + position_cars, cars_a[j] * 9.8 / (1 + cars_Gamma[j]) / 1000)
    ax_inset.scatter(cars_ss[ank] + position_cars, 0, s=50, facecolors='none', edgecolors='red', linewidths=1,
                     label='圈起来的点')

    # plt.text(45+position_cars, (min(cars_a[j])-1.5)*9.8/1000, str(j+1), fontsize=14, color='black')

    # 标注车组加速度为0的点
plt.show()
