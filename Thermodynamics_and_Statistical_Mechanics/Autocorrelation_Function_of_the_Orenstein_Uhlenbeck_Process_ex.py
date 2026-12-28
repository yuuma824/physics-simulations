# オルンシュタイン・ウーレンベック過程の自己相関関数
# Autocorrelation_Function_of_the_Orenstein_Uhlenbeck_Process_ex
# 処理速度遅め
 
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 12
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed=42)

M = 10000
dt = 0.01
T = 15.0  # αが小さい場合も平衡になるよう少し長めにする
N = round(T / dt)
D = 1.0
x_0 = 0

alphas = [0.5, 1.0, 2.0, 4.0]
colors = ["blue", "red", "green", "orange"]

max_lag = int(8.0 / dt)
tau = np.arange(max_lag + 1) * dt

fig, ax = plt.subplots(figsize=(8, 5))

for alpha, color in zip(alphas, colors):
    eta = rng.normal(0.0, 1.0, size=(M, N))
    positions = np.zeros((M, N + 1))
    positions[:, 0] = x_0
    
    for n in range(N):
        positions[:, n + 1] = positions[:, n] - alpha * positions[:, n] * dt + np.sqrt(2 * D * dt) * eta[:, n]
    
    x_eq = positions[:, 600:]
    
    C_sim = np.zeros(max_lag + 1)
    for k in range(max_lag + 1):
        if k == 0:
            C_sim[k] = np.mean(x_eq * x_eq)
        else:
            C_sim[k] = np.mean(x_eq[:, :-k] * x_eq[:, k:])
            
    
    ax.plot(tau, C_sim, color=color, label=rf"$\alpha = {alpha}$ ($\tau_c = {1/alpha:.2f}$)")
    ax.plot(tau, (D / alpha) * np.exp(-alpha * tau), linestyle="--", color="black", alpha=0.6)


ax.plot([], [], linestyle="--", color="black", alpha=0.6, label=r"理論曲線: $\frac{D}{\alpha}e^{-\alpha\tau}$")

ax.set_xlabel(r"時間差: $\tau$")
ax.set_ylabel(r"自己相関関数: $C(\tau)$")
ax.set_title(r"復元力 $\alpha$ による自己相関関数 $C(\tau)$ の変化")
ax.legend(loc="best")
ax.grid(linestyle="--", alpha=0.4)
ax.tick_params(direction="in", top=True, right=True)

fig.tight_layout()
plt.show()
