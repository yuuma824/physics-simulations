# 非対称ポテンシャルにおける1次元定常シュレーディンガー方程式
# 1D_TISE_in_Asymmetric_Potential_via_FDM
# hbar = m = 1

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 12
plt.rcParams["xtick.direction"] = "in"
plt.rcParams['font.family'] = 'Meiryo'
plt.rcParams['axes.unicode_minus'] = False

N =1000
x = np.linspace(-6, 6, N)
dx = x[1] - x[0]

K_mat = np.full(N, 1/(dx**2))
K_mat_u = np.full(N-1, -1/(2*(dx**2)))
K_mat_all = np.diag(K_mat) + np.diag(K_mat_u, k = -1) + np.diag(K_mat_u, k = +1)

V = 0.1* x**4 - 1.5* x**2 + 0.3* x

H = K_mat_all + np.diag(V)

E, psi = np.linalg.eigh(H)
psi = psi/ np.sqrt(dx)


fig, ax = plt.subplots(figsize = (8,5))
ax.plot(x, V, color = "black", linestyle = "-" , alpha = 0.5, label = r"Potential $V$(x)")

scale = 0.4
for i in range(5):
    ax.axhline(E[i], color="gray", linestyle=":", alpha=0.6)
    ax.plot(x, psi[:,i]*scale + E[i], label = f"n={i}")


ax.set_ylim(-7.0, 2.0)
ax.set_xlim(-5.0, 5.0)
ax.set_xlabel("Position x")
ax.set_ylabel(r"波動関数: $\psi$(x)")
ax.set_yticks([]) 
ax.set_title("1D_TISE_in_Asymmetric_Potential_via_FDM")
ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left")

fig.tight_layout()  
plt.show()
















