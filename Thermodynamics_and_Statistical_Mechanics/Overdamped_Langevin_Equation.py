# 過減衰ランジュバン方程式（オルンシュタイン・ウーレンベック過程）と熱平衡分布
# Overdamped_Langevin_Equation

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"]= 12
plt.rcParams["font.family"]= "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed = 42)

M = 10000 #粒子数
dt = 0.01
T = 6.0
N = round(T/dt) #ステップ数
alpha = 1.0 #復元力の強さ
D = 1.0 #拡散係数
x_0 = 0

t = np.arange(N + 1)* dt
eta = rng.normal(0.0, 1.0, size = (M, N))

# dx/dt = -αx + √(2D)・ξ(t)

positions = np.zeros((M, N + 1))
positions[:,0] = x_0
for n in range(N):
    positions[:, n + 1] = positions[:, n] - alpha * positions[:, n]*dt + np.sqrt(2* D* dt)* eta[:,n]

msd = np.mean((positions-x_0)**2, axis = 0) #一次元配列

y = D/alpha * (1 - np.exp(-2* alpha* t))

fig, axes = plt.subplots(1, 2, figsize = (12, 4.5))

axes[0].plot(t, msd, label =r"シミュレーション結果:MSD $\langle (x(t)-x_0)^2 \rangle$", color = "red")
axes[0].plot(t, y, label =r"理論曲線:$\langle(x(t) - x_0)^2 \rangle = \frac{D}{\alpha}\left(1-e^{-2\alpha t}\right)$", linestyle = "--", color = "black", alpha = 0.7)
axes[0].axhline(y = D/alpha, linestyle = "-.", linewidth = 1.5, alpha = 0.8, color = "blue", label =r"飽和値:$\frac{D}{\alpha}$")

axes[0].set_xlabel(r"時間:$t$")
axes[0].set_ylabel(r"平均二乗変位: $\langle (x(t)-x_0)^2 \rangle$")

axes[0].set_xlim(0,T)
axes[0].set_ylim(0, 1.15*(D/alpha))
axes[0].set_title("平均二乗変位 (MSD) の時間発展")

axes[0].legend(loc = "best")
axes[0].grid(linestyle = "--", alpha = 0.4)
axes[0].tick_params(direction="in", top = True, right = True)

sigma = np.sqrt(D/alpha)
x = np.linspace(x_0 - 4*sigma, x_0 + 4*sigma, 300)
P = 1/np.sqrt(2*np.pi*(D/alpha)) * np.exp(-x**2 / (2*D/alpha))

axes[1].hist(positions[:,-1], bins = 50, density = True, color = "skyblue", edgecolor="black",label=r"シミュレーション結果")
axes[1].plot(x, P, color = "red", linewidth = 2, label = r"理論曲線:ボルツマン分布: $P_{\mathrm{eq}}(x) = \sqrt{\frac{\alpha}{2\pi D}} \exp\left(-\frac{\alpha x^2}{2D}\right)$")

axes[1].set_xlabel(r"位置:$x$")
axes[1].set_ylabel(r"確率密度:$P(x,T)$")
axes[1].set_title(rf"時刻 $t={T}$ における確率密度分布")

axes[1].set_xlim(x_0 - 4*sigma, x_0 + 4*sigma)
axes[1].set_ylim(0, 0.6)

axes[1].legend(loc = "best")
axes[1].grid(linestyle = "--", alpha = 0.4)

fig.suptitle(
    f"過減衰ランジュバン方程式\n"
    rf"(粒子数:$M = {M}$, $\alpha = {alpha}$, $D = {D}$, $\Delta t = {dt}$, $x_0 = {x_0}$)",
    fontsize=13
)

fig.tight_layout()
plt.show()
