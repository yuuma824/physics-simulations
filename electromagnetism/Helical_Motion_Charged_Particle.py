from scipy.integrate import solve_ivp #Helical_Motion_Charged_Particle
import numpy as np
import matplotlib.pyplot as plt

m=1.0
q=1.0
B=[0.0,0.0,1.0]  
r0=[0.0,0.0,0.0]
v0=[1.0,0.0,0.5]
dt=0.05
t_max=20.0
t=np.arange(0,t_max,dt)

def HelicalMotion(t, state):
    r = state[0:3]
    v = state[3:6]
    a = (q/m) * np.cross(v, B) 
    return [*v, *a]


initial=r0+v0
sol = solve_ivp(HelicalMotion, [0, 20.0], initial, t_eval=t)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d') 

x,y,z = sol.y[0:3]
ax.plot(x, y, z, label="Trajectory", color="b")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Helical Motion in a Magnetic Field")
ax.legend()

plt.show()




