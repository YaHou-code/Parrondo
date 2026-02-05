import random
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
from tqdm import tqdm
import numpy as np

C = []    #个体资本
W = []    #胜负情况,01
r = []    #即时收益
d = np.random.rand(20, 20)    #平均适应度
Q1A = []
Q1B = []
Q2A = []
Q2B = []
act = []    #每轮动作
sta = []    #每轮状态
ep = 0.5    #探索率，随时间衰减
P2 = 0.1     #01邻居获胜时博弈B获胜概率
P3 = 0.7    #234邻居获胜时博弈B获胜概率
alpha = 0.15    #学习率
gama = 0.7    #折扣因子
for i in range(10000):
    C.append(0)    #资本初始化为0
    W.append(random.randint(0, 1))
    r.append(0)
    Q1A.append(random.uniform(-0.2, 0.2))
    Q1B.append(random.uniform(-0.2, 0.2))
    Q2A.append(random.uniform(-0.2, 0.2))
    Q2B.append(random.uniform(-0.2, 0.2))
    act.append(0)
    sta.append(0)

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
    #博弈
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

for x in tqdm(range(20)):
    P2 = (x + 1) / 20
    for y in range(20):
        P3 = (y + 1) / 20
        # palyb博弈
        d0 = 0
        for n in range(10):    #重复次数
            for i in range(10000):  # 资本初始化
                C[i] = 0
                W[i] = random.randint(0, 1)
            for t in range(1000):  # 1000MC步
                for i in range(10000):  # 博弈
                    playb()
                for i in range(10000):
                    if r[i] == -1:
                        W[i] = 0
                    elif r[i] == 1:
                        W[i] = 1
            dt = 0  # 统计
            for i in range(10000):
                dt = dt + C[i]
            dt = dt / 10000
            d0 = d0 + dt
        d0 = d0 / 10
        if d0 >= 0 :
            d[y][x] = 0
        else :
            # q博弈
            d1 = 0
            for n in range(10):  # 重复次数
                ep = 0.5
                for i in range(10000):  # 资本初始化
                    C[i] = 0
                    W[i] = random.randint(0, 1)
                    Q1A[i] = random.uniform(-0.2, 0.2)
                    Q1B[i] = random.uniform(-0.2, 0.2)
                    Q2A[i] = random.uniform(-0.2, 0.2)
                    Q2B[i] = random.uniform(-0.2, 0.2)
                    r[i] = 0
                    act[i] = 0
                    sta[i] = 0
                for t in range(1000):  # 1000MC步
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
                            else:
                                playb()
                                act[i] = 1
                        else:
                            if sta[i] == 0:
                                if Q1A[i] > Q1B[i]:
                                    playa()
                                    act[i] = 0
                                elif Q1A[i] <= Q1B[i]:
                                    playb()
                                    act[i] = 1
                            if sta[i] == 1:
                                if Q2A[i] > Q2B[i]:
                                    playa()
                                    act[i] = 0
                                elif Q2A[i] <= Q2B[i]:
                                    playb()
                                    act[i] = 1
                    if ep > 0.05:
                        ep = ep - 0.005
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
                dt = 0  # 统计
                for i in range(10000):
                    dt = dt + C[i]
                dt = dt / 10000
                d1 = d1 + dt
            d1 = d1 / 10
            d[y][x] = d1

d1 = np.rint(d).astype(int)
xlabels = []
ylabels = []
for i in np.arange(0.05,1.05,0.05):
    xlabels.append(i)
    ylabels.append(i)
xlabelss = np.round(xlabels,2)
ylabelss = np.round(ylabels,2)
plt.figure(figsize=(10, 8))
ax = sns.heatmap(d1, annot=True, fmt='d', cmap='RdBu_r', center=0, xticklabels = xlabelss, yticklabels = ylabelss, linewidths=0, cbar_kws={"shrink": 1})
ax.invert_yaxis()
plt.xlabel(r'$\mathrm{P}_2$', fontsize=18)
plt.ylabel(r'$\mathrm{P}_3$', fontsize=18)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
ax.xaxis.set_major_locator(ticker.IndexLocator(base=2, offset=0.5))
ax.yaxis.set_major_locator(ticker.IndexLocator(base=2, offset=0.5))
plt.tight_layout()
plt.show()
