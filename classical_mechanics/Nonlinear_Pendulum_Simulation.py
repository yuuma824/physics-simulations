import numpy as np#Nonlinear_Pendulum_Simulation_py4
import matplotlib.pyplot as plt

m=1
g=9.8
L=1
dt=0.01
t_max=10.0

t=np.arange(0,t_max,dt)
theta=np.zeros(len(t))
omega=np.zeros(len(t))

omega[0]=0
theta[0]=1.0

for i in range(len(t)-1):

 omega[i+1]=omega[i]-(g/L)*np.sin(theta[i])*dt
 theta[i+1]=theta[i]+omega[i]*dt

plt.plot(t, theta, label="Theta (Angle)")
plt.xlabel("Time [s]")
plt.ylabel("Angle [rad]")
plt.title("Non-linear Pendulum")
plt.legend()
plt.grid()
plt.show()