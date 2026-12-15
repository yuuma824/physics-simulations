from scipy.integrate import solve_ivp #Nonlinear_Pendulum_Using_the_Runge-Kutta_Method_py5
import numpy as np
import matplotlib.pyplot as plt

m=1
g=9.8
L=1
dt=0.01
t_max=50.0

t=np.arange(0,t_max,dt)
theta=np.zeros(len(t))
omega=np.zeros(len(t))

omega[0]=0
theta[0]=1.0

def oscillator(t, state):
    theta = state[0] 
    omega = state[1] 
    
    return [omega, -(g/L)*np.sin(theta)]

sol = solve_ivp(oscillator, [0, t_max], [theta[0], omega[0]], t_eval=t)

plt.plot(t, sol.y[0], label="Theta (Angle)")
plt.xlabel("Time [s]")
plt.ylabel("Angle [rad]")
plt.title("Non-linear Pendulum")
plt.legend()
plt.grid()
plt.show()