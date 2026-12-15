#Drift_motion_in_an_orthogonal_electromagnetic_field 
#直交電磁場中の E×B ドリフト運動

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m = 1.0
q = 1.0
t_max = 25.0
dt = 0.02

E = np.array([0.0, 0.5, 0.0])
B = np.array([0.0, 0.0, 1.0])
r0 = np.array([0.0, 0.0,0.0])
v0 = np.array([0.0, 0.0, 0.2])#ただのリストでもよいが後に使うためarray

initial = [*r0, *v0] #アンパックからのただのリスト

t = np.arange(0, t_max, dt)


def hel(t,state):
    v = state[3:6]
    a = q/m * (E+np.cross(v,B))
    return(*v,*a)


vd = np.cross(E,B)/np.linalg.norm(B)**2 #螺旋中心

sol = solve_ivp(hel, [0, t_max], initial, t_eval = t, rtol = 1e-8, atol = 1e-10)

x,y,z = sol.y[:3] #粒子の運動
x_drift, y_drift, z_drift = r0[:, None] + np.outer(vd + v0, t) #味噌
#r0[0] + vd[0]*t, r0[1] + vd[1]*t, r0[2] + (vd[2] + v0[2])*t

fig = plt.figure(figsize = (8,6))

ax = fig.add_subplot(111, projection='3d')
ax.plot(x, y, z, label = 'Particle Trajectory')
ax.plot(x_drift, y_drift + 0.5, z_drift, '--', label = 'Drift Center')

plt.title("Drift motion in an orthogonal electromagnetic field ")
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

ax.set_box_aspect((2, 1, 1))  

ax.view_init(elev=20, azim = 110)  # elev: 上下角度, azim: 左右回転角

ax.tick_params(axis='both', which='major', direction='in')
ax.tick_params(axis='z', which='major', direction='in')
plt.legend()
plt.show()
























