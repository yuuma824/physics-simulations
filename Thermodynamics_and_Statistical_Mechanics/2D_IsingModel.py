import numpy as np #2D_IsingModel
import matplotlib.pyplot as plt

N = 50
T = 1.0
steps = 150

spins = np.random.choice([-1, 1], size = (N, N))

for step in range(steps):
    for _ in range(N*N):

        i = np.random.randint(0,N)
        j = np.random.randint(0,N)

        up = spins[(i-1)%N, j]
        down = spins[(i+1)%N, j]
        left = spins[i, (j-1)%N]
        right = spins[i, (j+1)%N]

        nb_sum = up + down + left + right

        dE = 2* spins[i,j]*nb_sum

        if dE<0 or np.random.rand() < np.exp(-dE / T):
            spins[i,j] *= -1

print(f"1スピンあたりの平均磁化{np.mean(spins)}")

plt.rcParams['font.family'] = 'Meiryo'
plt.imshow(spins, cmap = 'coolwarm')
plt.colorbar()
plt.title(f"温度:T={T}, 1スピンあたりの平均磁化:m={np.mean(spins)}の 2D_IsingModel")
plt.show()
