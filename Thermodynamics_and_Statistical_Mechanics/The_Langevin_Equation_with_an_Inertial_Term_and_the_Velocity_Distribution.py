# 慣性項ありランジュバン方程式と速度分布
# The_Langevin_Equation_with_an_Inertial_Term_and_the_Velocity_Distribution

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 10
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed = 42)

M = 10000
dt = 0.01
T = 10.0
N = round(T/dt)
m = 1.0
gamma = 1.0 #粘性抵抗係数
k_BT = 1.0
x0 = 0
v0 = 0

d = gamma / m
noise = np.sqrt(2 * gamma * k_BT * dt) / m

t = np.arange(N + 1)*dt
eta = rng.normal(0.0, 1.0, size = (M, N))

pos = np.zeros((M, N + 1))
pos[:, 0] = x0
vel = np.zeros((M, N + 1))
vel[:, 0] = v0

for n in range(N):
    vel[:, n + 1] = vel[:, n] - d* vel[:, n] * dt + noise * eta[:, n]
    pos[:, n + 1] = pos[:, n] + vel[:, n] * dt

 #一次元配列
msd_vel = np.mean(vel**2, axis = 0) 

y = k_BT * (1 - np.exp(-2*(gamma / m)* t))/2#理論式

fig, axes = plt.subplots(1, 2, figsize = (14, 5))

axes[0].plot(
    t, msd_vel*m/2,
    label =r"各時刻のシミュレーションの平均運動エネルギー:$\langle K(t)\rangle = \frac{1}{2}m\langle v^2(t)\rangle$",
    color = "red")

axes[0].plot(
    t, y,
    label =r"理論曲線:$\langle K(t)\rangle = \frac{k_B T}{2}\left(1-e^{-2\left(\frac{\gamma}{m}\right)t}\right)$",
    linestyle = "--",
    color = "black",
    alpha = 0.7)
axes[0].axhline(y = k_BT/2, linestyle = "-.", linewidth = 1.2, alpha = 0.8, color = "blue", label =r"平衡値:$\frac{k_BT}{2}$")

axes[0].set_xlabel(r"時間:$t$")
axes[0].set_ylabel(r"平均運動エネルギー: $\langle K(t) \rangle$")

axes[0].set_xlim(0,T)
axes[0].set_ylim(0, 1.15*(k_BT/2))
axes[0].set_title("平均運動エネルギーの時間発展")

axes[0].legend(loc = "best")
axes[0].grid(linestyle = "--", alpha = 0.4)
axes[0].tick_params(direction="in", top = True, right = True)

sigma = np.sqrt(k_BT/m)
v = np.linspace(v0 - 4*sigma, v0 + 4*sigma, 300)
P = np.sqrt(m/(2*np.pi*k_BT)) * np.exp(-m*v**2 / (2*k_BT))

axes[1].hist(
    vel[:,-1],
    bins = 50, 
    density = True, 
    color = "skyblue", 
    edgecolor="black",
    label=r"シミュレーション結果"
    )
axes[1].plot(
    v, P, 
    color = "red", 
    linewidth = 2, 
    label = r"理論曲線:定常状態の速度分布: $P_{\mathrm{MB}}(v) = \sqrt{\frac{m}{2\pi k_B T} } e^{\left(-\frac{m v^2}{2k_B T}\right)}$"
    )

axes[1].set_xlabel(r"速度:$v$")
axes[1].set_ylabel(r"確率密度:$P_{\mathrm{MB}}(v,T)$")
axes[1].set_title(rf"時刻 $t={T}$ における確率密度分布")

axes[1].set_xlim(v0 - 4*sigma, v0 + 4*sigma)
axes[1].set_ylim(0, 0.7)

axes[1].legend(loc = "upper right")
axes[1].grid(linestyle = "--", alpha = 0.4)

fig.suptitle(
    f"慣性項ありランジュバン方程式\n"
    rf"$ M={M},\ m={m},\ \gamma = {gamma},\ k_B T={k_BT},\ \Delta t={dt},\ v_0={v0} $",
    fontsize=13
)

fig.tight_layout()
plt.show()
