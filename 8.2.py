import random
import matplotlib.pyplot as plt
from tqdm import tqdm
import numpy as np
import seaborn as sns
import matplotlib
matplotlib.use('TkAgg')

C = []    #个体资本
W = []    #胜负情况,01
PLAY = []    #选择playa or b
r = []    #即时收益
d = []    #rd博弈平均适应度
Q1A = []    #博弈Q表,1为奇数获胜邻居，2为偶数获胜邻居
Q1B = []
Q2A = []
Q2B = []
act = []    #每轮动作
sta = []    #每轮状态
d1 = np.random.rand(100, 100)    #某时刻收益分布
d2 = np.random.rand(100, 100)
d3 = np.random.rand(100, 100)
d4 = np.random.rand(100, 100)
P1 = 0.57    #选择博弈A的概率
P2 = 0.1     #13邻居获胜时博弈B获胜概率
P3 = 0.7    #024邻居获胜时博弈B获胜概率
alpha = 0.15    #学习率
gama = 0.7    #折扣因子
ep = 0.5    #探索率
for i in range(10000):
    C.append(0)    #资本初始化为0
    W.append(random.randint(0, 1))
    Q1A.append(0)
    Q1B.append(0)
    Q2A.append(0)
    Q2B.append(0)
    r.append(0)
    act.append(0)
    sta.append(0)
    PLAY.append(0)

def playa() :    #博弈A，合作模式，个体i无条件向j支付一个单位
    global C,r
    PA = random.random()
    #选择邻居
    if i >= 100 and i < 9900 and i % 100 != 0 and i % 100 != 99 :    #四邻居情况
        if PA < 0.25 :
            j = i - 100
        elif PA >= 0.25 and PA < 0.5 :
            j = i - 1
        elif PA >= 0.5 and PA < 0.75 :
            j = i + 1
        elif PA >= 0.75 :
            j = i + 100
    elif i < 100 and i % 100 != 0 and i % 100 != 99 :    #三邻居情况
        if PA < 0.33 :
            j = i - 1
        elif PA >= 0.33 and PA < 0.67 :
            j = i + 1
        elif PA >= 0.67 :
            j = i + 100
    elif i >= 9900 and i % 100 != 0 and i % 100 != 99 :
        if PA < 0.33 :
            j = i - 100
        elif PA >= 0.33 and PA < 0.67 :
            j = i - 1
        elif PA >= 0.67 :
            j = i + 1
    elif i >= 100 and i < 9900 and i % 100 == 0 :
        if PA < 0.33:
            j = i - 100
        elif PA >= 0.33 and PA < 0.67:
            j = i + 1
        elif PA >= 0.67:
            j = i + 100
    elif i >= 100 and i < 9900 and i % 100 == 99 :
        if PA < 0.33:
            j = i - 100
        elif PA >= 0.33 and PA < 0.67:
            j = i - 1
        elif PA >= 0.67:
            j = i + 100
    elif i == 0 :    #二邻居情况
        if PA < 0.5 :
            j = i + 1
        elif PA >= 0.5 :
            j = i + 100
    elif i == 99 :
        if PA < 0.5 :
            j = i - 1
        elif PA >= 0.5 :
            j = i + 100
    elif i == 9900 :
        if PA < 0.5 :
            j = i - 100
        elif PA >= 0.5 :
            j = i + 1
    elif i == 9999 :
        if PA < 0.5 :
            j = i - 100
        elif PA >= 0.5 :
            j = i - 1
    # 博弈
    P = random.random()
    if P < 0.5:
        C[i] = C[i] + 1
        C[j] = C[j] - 1
        r[i] = 1
    else:
        C[i] = C[i] - 1
        C[j] = C[j] + 1
        r[i] = -1

def playb() :    #博弈B，
    global C,r
    PB = random.random()
    if i >= 100 and i < 9900 and i % 100 != 0 and i % 100 != 99:  # 四邻居情况
        w = W[i - 100] + W[i - 1] + W[i + 1] + W[i + 100]
    elif i < 100 and i % 100 != 0 and i % 100 != 99:  # 三邻居情况
        w = W[i - 1] + W[i + 1] + W[i + 100]
    elif i >= 9900 and i % 100 != 0 and i % 100 != 99:
        w = W[i - 100] + W[i - 1] + W[i + 1]
    elif i >= 100 and i < 9900 and i % 100 == 0:
        w = W[i - 100] + W[i + 1] + W[i + 100]
    elif i >= 100 and i < 9900 and i % 100 == 99:
        w = W[i - 100] + W[i - 1] + W[i + 100]
    elif i == 0:  # 二邻居情况
        w = W[i + 1] + W[i + 100]
    elif i == 99:
        w = W[i - 1] + W[i + 100]
    elif i == 9900:
        w = W[i - 100] + W[i + 1]
    elif i == 9999:
        w = W[i - 100] + W[i - 1]
    if w == 0 or w == 1 :
        if PB <= P2 :
            C[i] = C[i] + 1
            r[i] = 1
        else :
            C[i] = C[i] - 1
            r[i] = - 1
    elif w == 2 or w == 3 or w == 4 :
        if PB <= P3 :
            C[i] = C[i] + 1
            r[i] = 1
        else :
            C[i] = C[i] - 1
            r[i] = - 1

for i in range(10000):  # 资本初始化
    Q1A[i] = random.uniform(-0.2, 0.2)
    Q1B[i] = random.uniform(-0.2, 0.2)
    Q2A[i] = random.uniform(-0.2, 0.2)
    Q2B[i] = random.uniform(-0.2, 0.2)
for t in tqdm(range(1000)):  # 1000MC步
    for i in range(10000):  # 博弈
        w = 0
        if i >= 100 and i < 9900 and i % 100 != 0 and i % 100 != 99:  # 四邻居情况
            w = W[i - 100] + W[i - 1] + W[i + 1] + W[i + 100]
        elif i < 100 and i % 100 != 0 and i % 100 != 99:  # 三邻居情况
            w = W[i - 1] + W[i + 1] + W[i + 100]
        elif i >= 9900 and i % 100 != 0 and i % 100 != 99:
            w = W[i - 100] + W[i - 1] + W[i + 1]
        elif i >= 100 and i < 9900 and i % 100 == 0:
            w = W[i - 100] + W[i + 1] + W[i + 100]
        elif i >= 100 and i < 9900 and i % 100 == 99:
            w = W[i - 100] + W[i - 1] + W[i + 100]
        elif i == 0:  # 二邻居情况
            w = W[i + 1] + W[i + 100]
        elif i == 99:
            w = W[i - 1] + W[i + 100]
        elif i == 9900:
            w = W[i - 100] + W[i + 1]
        elif i == 9999:
            w = W[i - 100] + W[i - 1]
        if w == 0 or w == 1:
            sta[i] = 0
        elif w == 2 or w == 3 or w == 4:
            sta[i] = 1
        Pe = random.random()
        if Pe < ep:
            P = random.random()
            if P <= 0.5:
                playa()
                act[i] = 0
                PLAY[i] = 1
            else:
                playb()
                act[i] = 1
                PLAY[i] = 0
        else:
            if sta[i] == 0:
                if Q1A[i] > Q1B[i]:
                    playa()
                    act[i] = 0
                    PLAY[i] = 1
                elif Q1A[i] <= Q1B[i]:
                    playb()
                    act[i] = 1
                    PLAY[i] = 0
            if sta[i] == 1:
                if Q2A[i] > Q2B[i]:
                    playa()
                    act[i] = 0
                    PLAY[i] = 1
                elif Q2A[i] <= Q2B[i]:
                    playb()
                    act[i] = 1
                    PLAY[i] = 0
    if ep > 0.05:
        ep = ep - 0.005
    dt = 0  # 统计
    for i in range(10000):
        dt = dt + C[i]
    dt = dt / 10000
    d.append(dt)
    for i in range(10000):
        if r[i] == -1:
            W[i] = 0
        elif r[i] == 1:
            W[i] = 1
    for i in range(10000):  # 更新Q表
        w = 0
        if i >= 100 and i < 9900 and i % 100 != 0 and i % 100 != 99:  # 四邻居情况
            w = W[i - 100] + W[i - 1] + W[i + 1] + W[i + 100]
        elif i < 100 and i % 100 != 0 and i % 100 != 99:  # 三邻居情况
            w = W[i - 1] + W[i + 1] + W[i + 100]
        elif i >= 9900 and i % 100 != 0 and i % 100 != 99:
            w = W[i - 100] + W[i - 1] + W[i + 1]
        elif i >= 100 and i < 9900 and i % 100 == 0:
            w = W[i - 100] + W[i + 1] + W[i + 100]
        elif i >= 100 and i < 9900 and i % 100 == 99:
            w = W[i - 100] + W[i - 1] + W[i + 100]
        elif i == 0:  # 二邻居情况
            w = W[i + 1] + W[i + 100]
        elif i == 99:
            w = W[i - 1] + W[i + 100]
        elif i == 9900:
            w = W[i - 100] + W[i + 1]
        elif i == 9999:
            w = W[i - 100] + W[i - 1]
        if w == 0 or w == 1:
            if Q1A[i] > Q1B[i]:
                maxQ = Q1A[i]
            else:
                maxQ = Q1B[i]
        elif w == 2 or w == 3 or w == 4:
            if Q2A[i] > Q2B[i]:
                maxQ = Q2A[i]
            else:
                maxQ = Q2B[i]
        if sta[i] == 0:
            if act[i] == 0:
                Q1A[i] = (1 - alpha) * Q1A[i] + alpha * (r[i] + gama * maxQ)
            elif act[i] == 1:
                Q1B[i] = (1 - alpha) * Q1B[i] + alpha * (r[i] + gama * maxQ)
        elif sta[i] == 1:
            if act[i] == 0:
                Q2A[i] = (1 - alpha) * Q2A[i] + alpha * (r[i] + gama * maxQ)
            elif act[i] == 1:
                Q2B[i] = (1 - alpha) * Q2B[i] + alpha * (r[i] + gama * maxQ)
    if t == 996:
        n = 0
        for x in range(100):
            for y in range(100):
                if r[n] == -1:
                    if PLAY[n] == 1:
                        d1[x][y] = -1
                    else:
                        d1[x][y] = -2
                elif r[n] == 1:
                    if PLAY[n] == 1:
                        d1[x][y] = 1
                    else:
                        d1[x][y] = 2
                n += 1
        Awin1 = 0
        Aplay1 = 0
        Bwin1 = 0
        Bplay1 = 0
        for x in range(10000):
            if PLAY[x] == 1:
                Aplay1 += 1
                if r[x] == 1:
                    Awin1 += 1
            if PLAY[x] == 0:
                Bplay1 += 1
                if r[x] == 1:
                    Bwin1 += 1
    if t == 997:
        n = 0
        for x in range(100):
            for y in range(100):
                if r[n] == -1:
                    if PLAY[n] == 1:
                        d2[x][y] = -1
                    else:
                        d2[x][y] = -2
                elif r[n] == 1:
                    if PLAY[n] == 1:
                        d2[x][y] = 1
                    else:
                        d2[x][y] = 2
                n += 1
        Awin2 = 0
        Aplay2 = 0
        Bwin2 = 0
        Bplay2 = 0
        for x in range(10000):
            if PLAY[x] == 1:
                Aplay2 += 1
                if r[x] == 1:
                    Awin2 += 1
            if PLAY[x] == 0:
                Bplay2 += 1
                if r[x] == 1:
                    Bwin2 += 1
    if t == 998:
        n = 0
        for x in range(100):
            for y in range(100):
                if r[n] == -1:
                    if PLAY[n] == 1:
                        d3[x][y] = -1
                    else:
                        d3[x][y] = -2
                elif r[n] == 1:
                    if PLAY[n] == 1:
                        d3[x][y] = 1
                    else:
                        d3[x][y] = 2
                n += 1
        Awin3 = 0
        Aplay3 = 0
        Bwin3 = 0
        Bplay3 = 0
        for x in range(10000):
            if PLAY[x] == 1:
                Aplay3 += 1
                if r[x] == 1:
                    Awin3 += 1
            if PLAY[x] == 0:
                Bplay3 += 1
                if r[x] == 1:
                    Bwin3 += 1
    if t == 999:
        n = 0
        for x in range(100):
            for y in range(100):
                if r[n] == -1:
                    if PLAY[n] == 1:
                        d4[x][y] = -1
                    else:
                        d4[x][y] = 1
                elif r[n] == 1:
                    if PLAY[n] == 1:
                        d4[x][y] = -2
                    else:
                        d4[x][y] = 2
                n += 1
        Awin4 = 0
        Aplay4 = 0
        Bwin4 = 0
        Bplay4 = 0
        for x in range(10000):
            if PLAY[x] == 1:
                Aplay4 += 1
                if r[x] == 1:
                    Awin4 += 1
            if PLAY[x] == 0:
                Bplay4 += 1
                if r[x] == 1:
                    Bwin4 += 1

from matplotlib.colors import ListedColormap, BoundaryNorm
colors = ['#FFB6C1', '#ADD8E6', '#00008B', '#8B0000']  # 对应 -2,-1,1,2
custom_cmap = ListedColormap(colors)
plt.figure(figsize=(10, 8))
plt.title('Reinforcement Learning Strategy', fontsize=24)
ax = sns.heatmap(d4, cmap="RdBu_r", center=0, linewidths=0, cbar=False)
ax.invert_yaxis()
ax.set_xticks([])  # 隐藏x轴刻度
ax.set_yticks([])  # 隐藏y轴刻度
plt.tight_layout()
plt.show()
print(d4)