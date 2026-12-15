import numpy as np#Nonlinear_Simple_Pendulum　
import matplotlib.pyplot as plt

dt = 0.01
L = 1.0
g = 9.8

t = np.arange(0, 10.0, dt)

theta = np.zeros(len(t))
omega = np.zeros(len(t))

theta[0] = 2.0
omega[0] = 0.0

for i in range(len(t)-1):
    omega[i+1] = omega[i] - g*np.sin(theta[i])*dt/L
    theta[i+1] = theta[i] + omega[i+1]*dt 

plt.plot(t,theta,label = "theta(t)")
plt.xlabel("t")
plt.ylabel("theta")
plt.title("Nonlinear_Simple_Pendulum")
plt.legend()
plt.grid()
plt.show()


 
