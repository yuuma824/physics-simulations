import numpy as np
import matplotlib.pyplot as plt

# 1. 空間のメッシュを作る（-5 から 5 までを 1000分割）
N = 1000
x = np.linspace(-5, 5, N)
dx = x[1] - x[0]

# 2. ポテンシャル V(x) の設定（調和振動子）
# ヒント: xの2乗は x**2 と書きます
V = 1/2*x**2 # <--- ここを埋める (0.5 * x^2)

# 3. ハミルトニアン行列 H の作成（ここは少し高度なので用意しました）
# 二階微分を行列の対角成分・非対角成分として表現しています
main_diag = 1.0 / (dx**2) + V
off_diag = -0.5 / (dx**2) * np.ones(N - 1)
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

# 4. 行列 H の固有値と固有ベクトルを計算
# 復習ポイント: np.linalg.eigh はエルミート行列の固有値を小さい順に出してくれる神関数です
E, psi = np.linalg.eigh(H)

# 5. 描画（基底状態から第2励起状態まで3つの波動関数をプロット）
plt.figure(figsize=(8, 5))

# psi[:, 0] が一番エネルギーが低い基底状態の波動関数データです。
# psi[:, 1] が次に低い状態... と続きます。
# plt.plot(横軸, 縦軸, label="名前") を使って3本線を引いてみてください。
# <--- ここを埋める（psi[:, 0], psi[:, 1], psi[:, 2] をプロット）
plt.plot(x, psi[:, 0], label="Ground State (n=0)")
plt.plot(x, psi[:, 1], label="1st Excited State (n=1)")
plt.plot(x, psi[:, 2], label="2nd Excited State (n=2)")

plt.xlabel("Position x")
plt.ylabel("Wavefunction psi(x)")
plt.title("Quantum Harmonic Oscillator")
plt.legend()
plt.grid()
plt.show()