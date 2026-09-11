import numpy as np
from matplotlib import pyplot as plt
from mpmath import linspace


def iplot(s, i, R, L, car_L, k, n, w, b, d, p):
    # 说明：1、函数iplot是用于根据线路参数和车辆定距计算车辆在任意时刻的实际倾斜角度值的；
    # 2、car_L是车辆全长，用于计算车组在推峰过程中的情况；
    # 3、k：精度，一般取0.01，代表每隔0.01m也就是1cm计算一次车辆实际倾斜角度和车辆所受合外力；
    # 4、n：车辆编号，用于在图中标注曲线代表的车辆编号；
    # 5、w，b：车辆单位风阻力和基本阻力，用于计算车辆加速度和绘制加速度曲线的。
    # 6、d表示是否计算力还是坡度值 -1 为力；1为坡度值，p表示车辆编号标注位置，可根据计算结果进行标注

    # 整个函数分为以下几部分：1、构造线路条件；2、计算车辆实际倾斜角度；3、绘制图像

    # 1、根据线路参数绘制线路的情况
    sun = np.array(s)  # 这是为了保证每次输入到函数中的线路情况不随函数执行发生变化
    ns = sun.size  # 由于问题的特殊性，线路的长度以及坡度的分段数是一致的。也就是ns=ni
    ni = ns

    # 这里是为了方便展示，在线路的两端，分别加上一个转向架中心距
    sun[0] = s[0] + 0.5 * L
    sun[ns - 1] = s[ns - 1] + 0.5 * L

    # 接下来构造路程节点，根据构造方法，应当是直线一段，圆曲线衔接，圆曲线之后再衔接直线。这样的话，整个线路的节点数量就是线段数量的2倍
    ss = np.zeros(int(2 * ns))
    ssk = np.zeros(int(2 * ns))

    # 下面这个循环得到了线路中节点的坐标ss,ssk是每个坡段有多少个模拟点。
    for j in range(1, 2 * ns):
        if j % 2 == 0:
            ss[j] = ss[j - 1] + R[int(j / 2 - 1)] * abs(i[int(j / 2)] - i[int(j / 2 - 1)]) / 1000
        else:
            ss[j] = ss[j - 1] + sun[int((j - 1) / 2)]
        ssk[j] = (ss[j] - ss[j - 1]) / k

    # 接下来需要构造相应精度的线长集合。

    ssmax: float = max(ss)
    sL = np.arange(0, ssmax, k)

    # 接下来将构造相应精度的坡度集合。
    ii = []
    for j in range(1, 2 * ns):
        if j % 2 == 0:
            if i[int(j / 2 - 1)] > i[int(j / 2)]:
                ii_temp = linspace(max(i[int(j / 2 - 1)], i[int(j / 2)]), min(i[int(j / 2 - 1)], i[int(j / 2)]),
                                   int(ssk[j]))
            else:
                ii_temp = linspace(min(i[int(j / 2 - 1)], i[int(j / 2)]), max(i[int(j / 2 - 1)], i[int(j / 2)]),
                                   int(ssk[j]))
        else:
            ii_temp = i[int((j - 1) / 2)] * np.ones(int(ssk[j]))
        ii = np.append(ii, ii_temp)

    if np.size(ii) == int(ssmax / k):
        ii = ii
    else:
        ii = np.append(ii, i[ni - 1] * np.ones(int(np.size(sL) - np.size(ii))))

    # 2、基本线路的情况构造完成了，接下来构造前后轮对的坡度差，也就是高差增长率的差
    # 首先，kL是车辆转向架中心盘的距离单位为m，也就是前后轮对的位置差
    kL = int(L / k)

    # 则我们要求的前后转向架的差就是间距为上述值的线路坡度参数作差得到的集合。
    # 首先这个集合的长度与线路集合的长度不同，其长度是在线路长度的基础上减去一个转向架中心盘的长度，也就是ssmax-L

    ii_front = ii[kL:]
    sL_front = sL[kL:] - L
    ii_last = ii[:int(np.size(sL) - kL)]
    sL_last = sL[:int(np.size(sL) - kL)]
    ii_middle = ii[int(kL / 2):int(np.size(sL) - kL / 2)]
    sL_middle = sL[int(kL / 2):int(np.size(sL) - kL / 2)] - L / 2

    # plt.figure(figsize=(15,10))

    # plt.plot(sL_middle+car_L,ii_middle,linewidth='1',color='b')#,label="线路的里程—坡度曲线")

    # plt.plot(sL_front,ii_front,color='g',label="前转向架所处坡度")
    # plt.plot(sL_last,ii_last,color='y',label="后转向架所处坡度")

    dii = ii_front - ii_last
    # plt.plot(sL_middle,dii,linestyle = 'dotted',color = 'k',label="前后转向架所处坡度的差")

    plt.xlabel("坐标里程/ m", fontsize=14)
    plt.ylabel("合外力/ N/kN", fontsize=14)

    # 3、计算车辆的实际倾斜角度，就是对前面的dii进行积分，现在需要进行优化
    ii_car = np.zeros(int(np.size(sL) - kL))
    for j in range(1, int(np.size(sL) - kL)):
        ii_car[j] = (ii_car[j - 1] + dii[j])
    ii_car = ii_car * k / L + i[0]

    a = ii_car + w * np.ones(np.size(ii_car)) + b * np.ones(np.size(ii_car))

    plt.plot(sL_middle + car_L, d * a, linewidth='1', color='r')  # ,label="车辆实际倾斜角度对应的坡度值")
    # plt.legend(fontsize=14)
    # 所以到这里为止，线路的构造以及车辆的实际倾斜角度的绘图就已经完成了，通过这个函数就可得到相应的图像以及参数。
    plt.text(105 + car_L, p, str(n + 1), fontsize=9, color='black')

    return ii_car, ii_middle, sL_middle
