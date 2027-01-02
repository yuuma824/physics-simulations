# オルンシュタイン・ウーレンベック過程の自己相関関数
# Autocorrelation_Function_of_the_Orenstein_Uhlenbeck_Process_using_fft
# 高速処理 
# FFT（ウィーナー・ヒンチンの定理）

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 12
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed=42)

M = 5000   
dt = 0.01
T = 15.0
N = round(T / dt)
D = 1.0
x_0 = 0

alphas = [0.5, 1.0, 2.0, 4.0]
colors = ["blue", "red", "green", "orange"]

max_lag = int(8.0 / dt)
tau = np.arange(max_lag + 1) * dt


eta = rng.normal(0.0, 1.0, size=(M, N))

fig, ax = plt.subplots(figsize=(8, 5))

for alpha, color in zip(alphas, colors):
    positions = np.zeros((M, N + 1))
    positions[:, 0] = x_0
    
    for n in range(N):
        positions[:, n + 1] = positions[:, n] - alpha * positions[:, n] * dt + np.sqrt(2 * D * dt) * eta[:, n]
    
    x_eq = positions[:, 600:] #定常状態と見なす後半901個を取り出す

    # FFTで全ペア自己相関を一括計算
    L = x_eq.shape[1] #901
    n_fft = 1 << (2 * L - 1).bit_length() #二進数の桁数を与える:2048までは0埋めする #2048
    #値.bit_length() は桁数
    # n_fft = 2*Lでもよい
    # 1. フーリエ変換して掛け算し、逆変換で戻す
    f = np.fft.rfft(x_eq, n=n_fft, axis=1) #x_eqを内部フーリエ変換,粒子数の分だけ行sに関数が連なっている
    acf_all = np.fft.irfft(f * np.conj(f), n=n_fft, axis=1)[:, :max_lag + 1]#取り出し、係数を順に配列に格納
    counts = L - np.arange(max_lag + 1) #係数が何個のデータから計算されているか
    C_sim = np.sum(acf_all, axis=0) / (M * counts) #例に(i,j)はi番目の粒子に関するjずらしの結果の和が入ってるから、全体からずらした分を引いた分の要素が詰まっている。

    
    ax.plot(tau, C_sim, color=color, label=rf"$\alpha = {alpha}$ ($\tau_c = {1/alpha:.2f}$)")
    ax.plot(tau, (D / alpha) * np.exp(-alpha * tau), linestyle="--", color="black", alpha=0.6)

ax.plot([], [], linestyle="--", color="black", alpha=0.6, label=r"理論曲線: $\frac{D}{\alpha}e^{-\alpha\tau}$")

ax.set_xlabel(r"時間差: $\tau$")
ax.set_ylabel(r"自己相関関数: $C(\tau)$")
ax.set_title(r"復元力 $\alpha$ による自己相関関数 $C(\tau)$ の変化")
ax.legend(loc="best")
ax.grid(linestyle="--", alpha=0.4)
ax.tick_params(direction = "in", top = True, right = True)

fig.tight_layout()
plt.show()
