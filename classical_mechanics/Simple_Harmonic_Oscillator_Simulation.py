import numpy as np #Simple_Harmonic_Oscillator_Simulation
import matplotlib.pyplot as plt 


m = 1.0      
k = 1.0      
dt = 0.01    
t_max = 10.0 

t = np.arange(0, t_max, dt) 
x = np.zeros(len(t)) 
v = np.zeros(len(t))

x[0] = 1.0   
v[0] = 0.0   

for i in range(len(t) - 1):
    x[i+1] = x[i] + v[i] * dt
    v[i+1] = v[i] - (k/m) * x[i] * dt

plt.plot(t, x, label="Position (x)")
plt.plot(t, v, label="Velocity (v)")
plt.xlabel("Time [s]")
plt.ylabel("Value")
plt.title("Simple Harmonic Oscillator")
plt.legend()
plt.grid()
plt.show()