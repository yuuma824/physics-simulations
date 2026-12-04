import numpy as np
import matplotlib.pyplot as plt

steps = np.random.choice([1, -1], size=100)
position = np.cumsum(steps)


plt.plot(position)

plt.title("Random Walk") 
plt.xlabel("Step")                
plt.ylabel("Position")            
plt.grid(True)                    
plt.show()