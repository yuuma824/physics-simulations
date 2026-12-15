from scipy.integrate import solve_ivp #万有引力
import numpy as np
import matplotlib.pyplot as plt

GM = 1.0
r0 = [1.0, 0.0]
v0 = [0.0, 0.8]
t = np.arange(0, 20.0, 0.01)

def orb(t, state):

    r = np.array(state[0:2])
    v = np.array(state[2:4])
    R = np.linalg.norm(r)
    a = -GM * (np.array(r) / (R**3))

    return [*v, *a]

initial = r0 + v0
sol = solve_ivp(orb, [0, 20.0], initial, t_eval=t)

plt.plot(sol.y[0], sol.y[1], label="Planet Orbit")
plt.plot(0, 0, 'ro', markersize=10, label="Sun")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.title("Planetary Orbit")
plt.gca().set_aspect('equal')
plt.legend(bbox_to_anchor=(1.05, 1.0), loc='upper left')
plt.tight_layout()
plt.grid()
plt.show()
