from scipy.integrate import solve_ivp #SDouble_Pendulum_Animation
from matplotlib.animation import FuncAnimation
import numpy as np
import matplotlib.pyplot as plt

g=9.8
m1=1.0
m2=1.0
L1=1.0
L2=1.0
dt=0.05
t_max=20.0
t = np.arange(0, t_max, 0.01)

def double_pendulum(t, state):
    theta1 = state[0]
    theta2 = state[1]
    omega1 = state[2]
    omega2 = state[3]

    delta_theta = theta1 - theta2
    den = 2 * m1 + m2 - m2 * np.cos(2 * delta_theta)

    num1_1 = -g * (2 * m1 + m2) * np.sin(theta1)
    num1_2 = -m2 * g * np.sin(theta1 - 2 * theta2)
    num1_3 = -2 * np.sin(delta_theta) * m2 * (omega2**2 * L2 + omega1**2 * L1 * np.cos(delta_theta))

    d_omega1 = (num1_1 + num1_2 + num1_3) / (L1 * den)
    d_omega2 = (2 * np.sin(delta_theta) * (omega1**2 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(theta1) + omega2**2 * L2 * m2 * np.cos(delta_theta))) / (L2 * den)

    return [omega1, omega2, d_omega1, d_omega2]

initial=[np.pi/2,np.pi/2,0,0]

sol=solve_ivp(double_pendulum, [0, t_max], initial, t_eval=t)

x1 = L1 * np.sin(sol.y[0])
y1 = -L1 * np.cos(sol.y[0]) 
x2 = x1 + L2 * np.sin(sol.y[1])
y2 = y1 - L2 * np.cos(sol.y[1])


fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-2.5, 2.5) 
ax.set_ylim(-2.5, 2.5)
ax.set_aspect('equal')
ax.grid()


line, = ax.plot([], [], 'o-', lw=2, color='black', markersize=6)
trace, = ax.plot([], [], '-', lw=1, color='red', alpha=0.5)

def update(frame):
    line.set_data([0, x1[frame], x2[frame]], [0, y1[frame], y2[frame]])
    trace.set_data(x2[:frame], y2[:frame])
    
    return line, trace

ani = FuncAnimation(fig, update, frames=len(t), interval=10, blit=True)

plt.title("Double Pendulum Animation")
plt.show()