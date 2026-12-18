#有限差分法を用いた二重井戸型ポテンシャル
#Double-Well_Potential_via_Finite_Difference_Method

import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Meiryo'
plt.rcParams['axes.unicode_minus'] = False

N = 1000
x = np.linspace(-5, 5, N)
dx = x[1] - x[0]

K_mat = np.full(N, 1.0/(dx)**2)
K_mat_u = np.full(N-1, -0.5/(dx)**2)
K_mat_all = np.diag(K_mat) + np.diag(K_mat_u, k = -1) + np.diag(K_mat_u, k = 1)

V = 0.1* x**4 - 1.5* x**2

H = K_mat_all + np.diag(V) 

E, psi = np.linalg.eigh(H)
psi = psi / np.sqrt(dx)


print(f"基底状態から第3励起状態まで4つのエネルギー固有値: {E[:4]}")


fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, V * 0.1, color="gray", linestyle="--", alpha=0.5, label="Potential V(x) (scaled)")

for i in range(4):
    ax.plot(x, psi[:, i], label=f"n={i}, E={E[i]:.3f}")

ax.set_ylim(-1.0, 1.0)
ax.set_xlabel("Position x")
ax.set_ylabel("波動関数: psi(x)")
ax.set_title("Double-Well Potential via Finite Difference Method")
ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left")

fig.tight_layout()  
plt.show()