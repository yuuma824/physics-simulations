# 外力なしの自由ブラウン運動,ウィーナー過程
# Wiener_processand_probability_density

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"]= 12
plt.rcParams["font.family"]= "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed = 42)

M = 10000 #粒子数
dt = 0.01
T = 5.0 #総時間
N = round(T/dt) #500ステップ
D = 1.0
x_0 = 0

t = np.arange(N + 1) * dt 

eta = rng.normal(0.0, 1.0, size =(M, N))
dx = np.sqrt(2*D*dt)*eta

x_init = np.full((M, 1), x_0)
positions =np.hstack([x_init , x_0 + np.cumsum(dx, axis = 1)])
msd = np.mean((positions-x_0)**2, axis = 0)

fig, axes = plt.subplots(1, 2, figsize = (12, 4.5))

axes[0].plot(t, msd, label =r"シミュレーション結果:MSD $\langle (x(t)-x_0)^2 \rangle$", color = "red")
axes[0].plot(t, 2*D*t, label =r"理論直線:$\langle(x(t) - x_0)^2 \rangle = 2Dt$", linestyle = "--", color = "black", alpha = 0.4)

axes[0].set_xlabel(r"時間:$t$")
axes[0].set_ylabel(r"平均二乗変位: $\langle (x(t)-x_0)^2 \rangle$")

axes[0].set_xlim(0,T)
axes[0].set_ylim(bottom = 0)
axes[0].set_title("平均二乗変位 (MSD) の時間発展")

axes[0].legend(loc = "best")
axes[0].grid(linestyle = "--", alpha = 0.4)
axes[0].tick_params(direction="in")

sigma = np.sqrt(2 * D * T)
x = np.linspace(x_0 - 4*sigma, x_0 + 4*sigma, 300)
P = 1/(np.sqrt(4*(np.pi)*D*T)) *np.exp(-(x-x_0)**2 / (4*D*T))


axes[1].hist(positions[:,-1], bins=50, density=True, color="skyblue", edgecolor="black")
axes[1].plot(x, P, color = "red", linewidth = 2, label = r"理論曲線:ガウス分布")

axes[1].set_xlabel(r"位置:$x$")
axes[1].set_ylabel(r"確率密度:$P(x,T)$")
axes[1].set_title(rf"時刻 $t={T}$ における確率密度分布")

axes[1].legend(loc = "best")
axes[1].grid(linestyle = "--", alpha = 0.4)


fig.suptitle("1次元自由ブラウン運動（ウィーナー過程）のシミュレーション", fontsize = 14)

fig.tight_layout()
plt.show()