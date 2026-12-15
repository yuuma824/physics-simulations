import numpy as np #1D_Random_Walk
import matplotlib.pyplot as plt

N = 1000000
M = 10

for i in range(M):
    steps = np.random.choice([-1, 1],size = N)
    x = np.cumsum(steps)
    plt.plot(x,label = f"Particle {i+1}")

plt.xlabel("steps")
plt.ylabel("Position")
plt.title("1D_Random_Walk")
plt.legend(loc='upper right')
plt.grid()
plt.show()