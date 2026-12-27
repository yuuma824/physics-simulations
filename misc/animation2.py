import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

t = np.linspace(0, 2*np.pi, 100)
x_data = np.cos(t)
y_data = np.sin(t)

fig, ax = plt.subplots(figsize=(7, 3))
ax.set_xlim(-1.2, 1.2)     
ax.set_ylim(-1.2, 1.2)    
ax.set_aspect("equal")
ax.grid(True)


dot, = ax.plot([], [], 'ro', markersize=12)
trace, = ax.plot([],[], "b-", linewidth = 2, alpha = 0.6)

def update(frame):
    dot.set_data([x_data[frame]], [y_data[frame]])
    trace.set_data(x_data[max(0, frame - 15):frame + 1], y_data[max(0, frame - 15):frame + 1])
    return dot, trace


ani = FuncAnimation(fig, update, frames=len(t), interval=30, blit=True)

plt.show()