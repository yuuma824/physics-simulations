#1次元ランダムウォークの拡散則と平均二乗変位（MSD）
# 1d_random_walk_diffusion_and_msd

import numpy as np
import matplotlib.pyplot as plt


plt.rcParams['font.family'] = 'Meiryo'
plt.rcParams["font.size"] = 11
plt.rcParams["xtick.direction"] = "in"
plt.rcParams["ytick.direction"] = "in"

M = 5000 #粒子数
N = 500 #ステップ数

steps = np.random.choice([-1, 1], size = (M, N))
positions = np.cumsum(steps, axis = 1)

msd = np.mean(positions**2, axis = 0)#平均二乗変位:長さ500の1次元配列

t = np.arange(1, N + 1)

fig, ax = plt.subplots(figsize = (7,5))

ax.plot(t, t, label = r"$\langle x^2 \rangle =  2Dt\ (D=0.5)$", color='black')
ax.plot(t, msd, label ="Simulation Results", color = "Red", linestyle = "--")


ax.set_xlabel(r"time $t$")
ax.set_ylabel(r"Mean Squared Displacement $\langle x^2 \rangle$")
ax.set_title("1D Random Walk: Diffusion and MSD")

ax.set_xlim(0, N)
ax.set_ylim(0, N)


ax.legend(loc = "best", frameon = False)
ax.grid(linestyle = "--", alpha= 0.4)
fig.tight_layout()

plt.show()

