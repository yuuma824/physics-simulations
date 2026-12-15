import numpy as np #The_Metropolis_Method_for_the_IsingModel
import matplotlib.pyplot as plt

N = 20          
T = 2.0         
steps = 500     

spins = np.random.choice([-1, 1], size=(N, N))

for step in range(steps):          
    for _ in range(N * N):       
        
        i = np.random.randint(0, N)
        j = np.random.randint(0, N)
        
        nb_sum = (spins[(i - 1) % N, j] + 
                  spins[(i + 1) % N, j] + 
                  spins[i, (j - 1) % N] + 
                  spins[i, (j + 1) % N])
        
        dE = 2 * spins[i, j] * nb_sum
        
        if dE <= 0 or np.random.rand() < np.exp(-dE / T):
            spins[i, j] *= -1     

plt.imshow(spins, cmap='coolwarm')
plt.colorbar()
plt.title(f"2D Ising Model (T = {T}, {steps} MCS)")
plt.show()