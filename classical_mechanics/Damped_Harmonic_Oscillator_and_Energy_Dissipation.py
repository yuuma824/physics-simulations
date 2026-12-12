import numpy as np #Damped_Harmonic_Oscillator_and_Energy_Dissipation
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m = 1.0
k = 4.0
gamma = 0.3
dt = 0.02
t_max = 20.0
t = np.arange(0.0, t_max, dt)
x_0, v_0 = 2.0, 0.0

def osi(t,state):
    x,v= state
    return(v, -k/m *x - gamma/m * v)

initial_state = [x_0, v_0]

sol = solve_ivp(osi, [0.0, t_max], initial_state, t_eval = t, rtol = 1e-8, atol = 1e-10)

E_t = k/2 * sol.y[0]**2 + m/2 * sol.y[1]**2 #一次元配列

fig,(ax1, ax2) = plt.subplots(1,2, figsize = (12,5))

ax1.plot(t, sol.y[0], label = "Position")
ax1.plot(t, sol.y[1], label = "Velocity")
ax1.set(xlabel = "t", ylabel = "x(t),v(t)",title = "Position and Velocity")
ax1.grid()

ax2.plot(t, E_t, label = "Total Energy")
ax2.set(xlabel = "t", ylabel = "E(t)", title = "Reduction of Total Energy")
ax2.grid()

ax1.legend()
ax2.legend()

plt.tight_layout()
plt.show()