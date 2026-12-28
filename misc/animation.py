import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


x_data = np.linspace(0, 10, 100)
y_data = np.sin(x_data)


fig, ax = plt.subplots(figsize=(7, 3))
ax.set_xlim(0, 10)     
ax.set_ylim(-1.5, 1.5)     
ax.grid(True)

dot, = ax.plot([], [], "ro", markersize = 12)

trace, = ax.plot([],[], "b-", linewidth = 2, alpha = 0.6)

def update(frame):
    dot.set_data([x_data[frame]], [y_data[frame]])
    trace.set_data(x_data[:frame + 1], y_data[:frame + 1])
    return dot, trace


ani = FuncAnimation(fig, update, frames=len(x_data), interval=30, blit=True)

plt.show()