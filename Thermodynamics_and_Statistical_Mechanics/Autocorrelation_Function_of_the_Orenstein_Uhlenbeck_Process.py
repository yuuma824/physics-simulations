# オルンシュタイン・ウーレンベック過程の自己相関関数
# Autocorrelation_Function_of_the_Orenstein_Uhlenbeck_Process

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"]= 12
plt.rcParams["font.family"]= "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed = 42)

M = 10000 #粒子数
dt = 0.01
T = 10.0
N = round(T/dt) #ステップ数:1000
alpha = 1.0 #復元力の強さ
D = 1.0 #拡散係数
x_0 = 0
max_tau = 4.0

eta = rng.normal(0.0, 1.0, size = (M, N))

# dx/dt = -αx + √(2D)・ξ(t)

positions = np.zeros((M, N + 1))
positions[:,0] = x_0
for n in range(N):
    positions[:, n + 1] = positions[:, n] - alpha * positions[:, n]*dt + np.sqrt(2* D* dt)* eta[:,n]


#定常状態の切り出し
x_eq = positions[:, 400:]#601個

max_lag = int(max_tau/dt) # tau = k*dt のk,dt = 0.01, ステップ数,401
tau = np.arange(max_lag + 1)*dt
C_sim = np.zeros(max_lag + 1)

for k in range(max_lag + 1):
    if k == 0:
        C_sim[k] = np.mean(x_eq * x_eq)
    else:
        C_sim[k] = np.mean(x_eq[:, :-k] * x_eq[:, k:])


fig, ax = plt.subplots(figsize = (8, 5))

ax.plot(tau, C_sim, label =r"シミュレーション結果", color = "red")
ax.plot(tau, D/alpha * np.exp(-alpha * tau), label =r"平衡状態における位置の自己相関関数:$C(\tau)=\frac{D}{\alpha}e^{-\alpha\tau}$", linestyle = "--", color = "black", alpha = 0.7)

ax.set_xlabel(r"時間差:$\tau$")
ax.set_ylabel(r"位置の自己相関関数:$C(\tau)$")

ax.set_title("オルンシュタイン・ウーレンベック過程の自己相関関数")

ax.legend(loc = "best")
ax.grid(linestyle = "--", alpha = 0.4)
ax.tick_params(direction="in", top = True, right = True)

fig.tight_layout()
plt.show()
