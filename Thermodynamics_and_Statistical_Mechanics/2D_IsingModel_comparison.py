import numpy as np #2D_IsingModel_comparison
import matplotlib.pyplot as plt


plt.rcParams['font.family'] = 'Meiryo'

N = 40
T = [4.0, 1.5]# T_HIGH, T_LOW
MC_STEP = 300

results = []   

for t in T:
    spins = np.random.choice([-1,1], size = (N,N))

    for _ in range(MC_STEP):
        for _ in range(N*N):
            i = np.random.randint(0,N)
            j = np.random.randint(0,N)
        
            up = spins[(i-1)%N,j]
            down = spins[(i+1)%N, j]
            left = spins[i, (j-1)%N]
            right = spins[i, (j+1)%N]
        
            s_total = up + down + right + left
        
            dE = 2* spins[i,j]* s_total 
        
        
            if dE<0 or np.random.rand() < np.exp(-dE/t):
                spins[i,j] *=-1

    results.append(spins)

fig, axes = plt.subplots(1, 2, figsize=(10, 4.8), constrained_layout=True)#キャンパスの余白調整
fig.suptitle("2D イジングモデルの温度比較", fontsize=14)

for ax, t, spins in zip(axes, T, results):
    im = ax.imshow(spins, cmap='coolwarm', vmin=-1, vmax=1)
    ax.set_title(f"温度 T = {t}\n平均磁化 m = {np.mean(spins):.3f}", fontsize=11)

cbar = fig.colorbar(im, ax=axes, ticks=[-1, 1], shrink=0.85)
cbar.set_label("スピン状態")

plt.show()


