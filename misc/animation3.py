import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


L = 1.0                                      
t = np.linspace(0, 10, 300)                 
theta = 0.8 * np.cos(3.0 * t)        


x = L * np.sin(theta)
y = -L * np.cos(theta)


fig, ax = plt.subplots(figsize=(5, 5))
ax.set_xlim(-1.3, 1.3)
ax.set_ylim(-1.3, 0.3)
ax.set_aspect("equal")
ax.grid(True)


rod, = ax.plot([], [], 'o-', color='black', linewidth=2, markersize=10)
trace, = ax.plot([], [], "r-", alpha = 0.5)

def update(frame):
    rod.set_data([0, x[frame]], [0, y[frame]])
    trace.set_data(x[max(0, frame-15):frame + 1], y[max(0, frame-15):frame + 1])
    return rod, trace

ani = FuncAnimation(fig, update, frames=len(t), interval=20, blit=True)
plt.show()