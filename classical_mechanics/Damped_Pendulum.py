from scipy.integrate import solve_ivp  #Damped_Pendulum
import numpy as np
import matplotlib.pyplot as plt

m=1
g=9.8
L=1
gamma=0.5
t=np.arange(0,20.0,0.01)

def Damped(t, state):
    theta = state[0] 
    omega = state[1] 
    
    return [omega, -(g/L)*np.sin(theta)-gamma*omega]

initial=[3.0,0.0]

sol = solve_ivp(Damped, [0, 20.0], initial, t_eval=t)

plt.plot(t, sol.y[0], label="Theta (Angle)")
plt.xlabel("Time [s]")
plt.ylabel("Angle [rad]")
plt.title("Damped Pendulum")
plt.legend()
plt.grid()
plt.show()