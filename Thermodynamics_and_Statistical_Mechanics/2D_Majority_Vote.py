import numpy as np#多数決モデル
import matplotlib.pyplot as plt

N = 20         
steps = 100 

world_map = np.random.choice([1, -1], size=(N, N))

def update_territory(input_map):
    for _ in range(N * N): 
        i = np.random.randint(0, N)
        j = np.random.randint(0, N)
        
        up = input_map[(i-1)%N, j]
        down = input_map[(i+1)%N, j]
        left = input_map[i, (j-1)%N]
        right = input_map[i, (j+1)%N]
        nb_sum = up + down + left + right
        
        if nb_sum > 0:
            input_map[i, j] = 1 
        elif nb_sum < 0:
            input_map[i, j] = -1 
            
    return input_map


for step in range(steps):
    
    world_map = update_territory(world_map)

plt.imshow(world_map, cmap='RdBu')
plt.title("Voter Model")
plt.colorbar()
plt.show()