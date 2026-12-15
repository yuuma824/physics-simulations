import numpy as np #2-D_lattice
import matplotlib.pyplot as plt

N = 100
i,j = 99,99

spins = np.random.choice([-1,1], size = (N, N))

up = spins[(i-1)%N, j]
down = spins[(i + 1)%N, j]
left = spins[i, (j-1)%N]
right = spins[i, (j+1)%N]

nb_sum = up + down + left + right

print("右下カド(99, 99)のスピン:", spins[99, 99])
print("上下左右4マスの合計 nb_sum:", nb_sum)

plt.imshow(spins, cmap = 'coolwarm')
plt.colorbar()
plt.title("2-D_lattice")
plt.show()

