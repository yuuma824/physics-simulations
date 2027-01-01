import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

g = 9.8
m1, m2 = 1.0, 1.0
L1, L2 = 1.0, 1.0
t_max = 20.0
dt = 0.02
t = np.arange(0, t_max, dt)


def double_pendulum(t, state):
    theta1, theta2, omega1, omega2 = state
    delta = theta1 - theta2
    den = 2 * m1 + m2 - m2 * np.cos(2 * delta)
    d_omega1 = (
        -g * (2 * m1 + m2) * np.sin(theta1)
        - m2 * g * np.sin(theta1 - 2 * theta2)
        - 2 * np.sin(delta) * m2 * (omega2**2 * L2 + omega1**2 * L1 * np.cos(delta))
    ) / (L1 * den)
    d_omega2 = (
        2
        * np.sin(delta)
        * (
            omega1**2 * L1 * (m1 + m2)
            + g * (m1 + m2) * np.cos(theta1)
            + omega2**2 * L2 * m2 * np.cos(delta)
        )
    ) / (L2 * den)
    return [omega1, omega2, d_omega1, d_omega2]


initial = [np.pi / 2, np.pi / 2, 0.0, 0.0]
sol = solve_ivp(double_pendulum, [0, t_max], initial, t_eval=t, rtol=1e-8, atol=1e-10)

x1 = L1 * np.sin(sol.y[0])
y1 = -L1 * np.cos(sol.y[0])
x2 = x1 + L2 * np.sin(sol.y[1])
y2 = y1 - L2 * np.cos(sol.y[1])

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-2.3, 2.3)
ax.set_ylim(-2.3, 2.3)
ax.set_aspect("equal")
ax.grid(True)
ax.set_title("Double Pendulum Animation")

rod, = ax.plot([], [], 'o-', color='black', linewidth=2, markersize=8)
trace, = ax.plot([], [], 'r-', linewidth=1.2, alpha=0.6)
time_text = ax.text(0.05, 0.92, '', transform=ax.transAxes)


def update(frame):
    rod.set_data([0, x1[frame], x2[frame]], [0, y1[frame], y2[frame]])
    trace.set_data(x2[max(0, frame - 40):frame + 1], y2[max(0, frame - 40):frame + 1])
    time_text.set_text(f't = {t[frame]:.2f} s')
    return rod, trace, time_text


ani = FuncAnimation(fig, update, frames=len(t), interval=20, blit=True)
plt.show()
