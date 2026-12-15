from scipy.integrate import solve_ivp
import numpy as np
import matplotlib.pyplot as plt

B = [0.0, 0.0, 1.0]
t = np.arange(0, 20.0, 0.05)

def HelicalMotion(t, state):
    return [*state[3:6], *np.cross(state[3:6], B)]

sol = solve_ivp(HelicalMotion, [0, 20.0], [0,0,0, 1,0,0.5], t_eval=t)

ax = plt.figure().add_subplot(projection='3d')
ax.plot(*sol.y[:3], label="Trajectory", color="b") 
ax.set(xlabel="X", ylabel="Y", zlabel="Z", title="Helical Motion in a Magnetic Field") 
ax.legend()

plt.show()