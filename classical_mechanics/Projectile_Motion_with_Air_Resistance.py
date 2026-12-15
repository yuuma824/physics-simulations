import numpy as np#Projectile_Motion_with_Air_Resistance
import matplotlib.pyplot as plt

m = 1.0      
g = 9.8      
b = 0.5     
dt = 0.01    
t_max = 5.0  

t = np.arange(0, t_max, dt)
x = np.zeros(len(t))
y = np.zeros(len(t))
vx = np.zeros(len(t))
vy = np.zeros(len(t))

v0 = 20.0
theta = np.radians(45)
x[0], y[0] = 0.0, 0.0
vx[0] = v0 * np.cos(theta)
vy[0] = v0 * np.sin(theta)

for i in range(len(t) - 1):
    x[i+1] = x[i] + vx[i] * dt
    y[i+1] = y[i] + vy[i] * dt
    
    vx[i+1] = vx[i] - (b/m) * vx[i] * dt
    vy[i+1] = vy[i] - (g + (b/m) * vy[i]) * dt

    if y[i+1] < 0:
        x = x[:i+2]
        y = y[:i+2]
        break

plt.figure(figsize=(8, 4)) 
plt.plot(x, y, label="Trajectory (with drag)", color="red")
plt.xlabel("Distance x [m]")
plt.ylabel("Height y [m]")
plt.title("Projectile Motion with Air Resistance")
plt.axhline(0, color='black', linestyle='--') 
plt.legend()
plt.grid()
plt.show()