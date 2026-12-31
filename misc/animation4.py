import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp


g = 9.8
L = 1.0
t_max = 10.0
dt = 0.02
t = np.arange(0, t_max, dt)

def pendulum(t, state):
    theta, omega = state
    return [omega, -(g / L) * np.sin(theta)]


sol = solve_ivp(pendulum, [0, t_max], [2.5, 0.0], t_eval=t, rtol=1e-8, atol=1e-10)


theta = sol.y[0]
x = L * np.sin(theta)
y = -L * np.cos(theta)


fig, ax = plt.subplots(figsize=(5, 5))
ax.set_xlim(-1.3, 1.3)
ax.set_ylim(-1.3, 1.3)   
ax.set_aspect("equal")
ax.grid(True)


rod, = ax.plot([], [], 'o-', color='black', linewidth=2, markersize=10)
trace, = ax.plot([], [], 'r-', alpha=0.5)
time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)


def update(frame):
    rod.set_data([0, x[frame]], [0, y[frame]])
    trace.set_data(x[max(0, frame - 20):frame + 1], y[max(0, frame - 20):frame + 1])
    time_text.set_text(f't = {t[frame]:.2f} s')
    return rod, trace, time_text


ani = FuncAnimation(fig, update, frames=len(t), interval=20, blit=True)
plt.show()