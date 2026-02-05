import random
import matplotlib.pyplot as plt

C = []    #个体资本
W = []    #胜负情况,01
d0 = []    #playa博弈总体平均适应度
d1 = []    #playb博弈总体平均适应度
d2 = []    #rd博弈总体平均适应度
d3 = []    #AB博弈总体平均适应度
d4 = []    #Q学习博弈总体平均适应度
Q1A = []    #博弈Q表,1为奇数获胜邻居，2为偶数获胜邻居
Q1B = []
Q2A = []
Q2B = []
r = []    #即时收益
act = []    #每轮动作
sta = []    #每轮状态
P1 = 0.57    #选择博弈A的概率
P2 = 0.1     #01邻居获胜时博弈B获胜概率
P3 = 0.7    #234邻居获胜时博弈B获胜概率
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
for t in range(1000):
    d0.append(0)
    d1.append(0)
    d2.append(0)
    d3.append(0)
    d4.append(0)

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

#palya博弈
for n in range(10):    #重复次数
    for i in range(10000):  # 资本初始化
        C[i] = 0
        W[i] = random.randint(0, 1)
    for t in range(1000):  # 1000MC步
        for i in range(10000):    #博弈
            playa()
        dt = 0    #统计
        for i in range(10000):
            dt = dt + C[i]
        dt = dt / 10000
        d0[t] = d0[t] + dt
        for i in range(10000):
            if r[i] == -1:
                W[i] = 0
            elif r[i] == 1:
                W[i] = 1
for t in range(1000):
    d0[t] = d0[t] / 10

#palyb博弈
for n in range(10):    #重复次数
    for i in range(10000):  # 资本初始化
        C[i] = 0
        W[i] = random.randint(0, 1)
    for t in range(1000):  # 1000MC步
        for i in range(10000):    #博弈
            playb()
        dt = 0    #统计
        for i in range(10000):
            dt = dt + C[i]
        dt = dt / 10000
        d1[t] = d1[t] + dt
        for i in range(10000):
            if r[i] == -1:
                W[i] = 0
            elif r[i] == 1:
                W[i] = 1
for t in range(1000):
    d1[t] = d1[t] / 10

#rd博弈
for n in range(10):    #重复次数
    for i in range(10000):  # 资本初始化
        C[i] = 0
        W[i] = random.randint(0, 1)
    for t in range(1000):  # 1000MC步
        for i in range(10000):    #博弈
            P = random.random()
            if P <= P1:
                playa()
            else:
                playb()
        dt = 0  # 统计
        for i in range(10000):
            dt = dt + C[i]
        dt = dt / 10000
        d2[t] = d2[t] + dt
        for i in range(10000):
            if r[i] == -1:
                W[i] = 0
            elif r[i] == 1:
                W[i] = 1
for t in range(1000):
    d2[t] = d2[t] / 10

#AB博弈
for n in range(10):    #重复次数
    for i in range(10000):  # 资本初始化
        C[i] = 0
        W[i] = random.randint(0, 1)
    k = 0  # 循环计数参量
    for t in range(1000):  # 1000MC步
        for i in range(10000):
            if k % 2 == 0:
                playa()
            else:
                playb()
            k = k + 1
        dt = 0    #统计
        for i in range(10000):
            dt = dt + C[i]
        dt = dt / 10000
        d3[t] = d3[t] + dt
        for i in range(10000):
            if r[i] == -1:
                W[i] = 0
            elif r[i] == 1:
                W[i] = 1
for t in range(1000):
    d3[t] = d3[t] / 10

#Q学习博弈
for n in range(10):    #重复次数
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
        dt = 0    #统计
        for i in range(10000):
            dt = dt + C[i]
        dt = dt / 10000
        d4[t] = d4[t] + dt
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
for t in range(1000):
    d4[t] = d4[t] / 10

plt.figure()
plt.plot(d0,label="Only Game A")
plt.plot(d1,label="Only Game B")
plt.plot(d2,label="Random")
plt.plot(d3,label="ABAB")
plt.plot(d4,label="Q-learning")
plt.title('Competition Mode', fontsize=24)
plt.xlabel('time', fontsize=18)
plt.ylabel('d', fontsize=18)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
plt.legend()
plt.show()
