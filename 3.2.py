import random
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
from tqdm import tqdm
import numpy as np

C = []    #个体资本
W = []    #胜负情况,01
r = []    #即时收益
d = np.random.rand(20, 20)    #rd博弈平均适应度
P1 = 0.5    #选择博弈A的概率
P2 = 0.9     #01邻居获胜时博弈B获胜概率
P3 = 0.1    #234邻居获胜时博弈B获胜概率
for i in range(10000):
    C.append(0)    #资本初始化为0
    W.append(random.randint(0, 1))
    r.append(0)

def playa() :    #博弈A，竞争模式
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
            # rd博弈
            d1 = 0
            for n in range(10):  # 重复次数
                for i in range(10000):  # 资本初始化
                    C[i] = 0
                    W[i] = random.randint(0, 1)
                for t in range(1000):  # 1000MC步
                    for i in range(10000):  # 博弈
                        P = random.random()
                        if P <= P1:
                            playa()
                        else:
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

