import numpy as np #2D_Projectile_Motion_with_Air_Resistance #3
import matplotlib.pyplot as plt

m = 1.0
g = 9.8
b = 0.3
v_0 = 25
dt = 0.01
theta = np.radians(60)

t = np.arange(0, 10.0, dt)
x = np.zeros(len(t))
y = np.zeros(len(t))
v_x = np.zeros(len(t))
v_y = np.zeros(len(t))

x[0], y[0] = 0, 0
v_x[0] = v_0 * np.cos(theta)
v_y[0] = v_0 * np.sin(theta)

for i in range(len(t) - 1):

    v_x[i+1] = v_x[i] - b * v_x[i] * dt / m
    v_y[i+1] = v_y[i] - (g + b*v_y[i]/ m)*dt

    x[i+1] = x[i] + v_x[i+1]*dt
    y[i+1] = y[i] + v_y[i+1]*dt

    if y[i+1] < 0 :
        x = x[:i+2]
        y = y[:i+2]
        break

plt.plot(x,y,label = "y(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.title("2D_Projectile_Motion_with_Air_Resistance")
plt.axhline(0, color = 'black', linestyle = '-')
plt.legend()
plt.grid()
plt.show()