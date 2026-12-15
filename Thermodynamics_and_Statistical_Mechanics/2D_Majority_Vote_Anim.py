import numpy as np#多数決モデル
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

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

fig, ax = plt.subplots()

im = ax.imshow(world_map, cmap='RdBu', vmin=-1, vmax=1)
ax.set_title("Voter Model Animation")
fig.colorbar(im)

def animate(frame):
    global world_map 
    
    world_map = update_territory(world_map)
    
    im.set_array(world_map)
    return [im]

ani = FuncAnimation(fig, animate, frames=steps, interval=50, blit=True)

plt.show()