import numpy as np #The_Magnetic_Field_Created_by_Two_Parallel_Currents
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt


I1 = 1.0
I2 = -1.0
x1,y1 = -1.0, 0.0
x2,y2 = 1.0, 0.0

x = np.linspace(-3,3,100)
y = np.linspace(-3,3,100)

X,Y = np.meshgrid(x,y)

r1 = np.sqrt((X-x1)**2 + (Y-y1)**2 )
r1[r1 < 0.15] = 0.15
Bx_1 = -(Y-y1)/((X-x1)**2 + (Y-y1)**2 ) 
By_1 = (X-x1)/((X-x1)**2 + (Y-y1)**2)


r2 = np.sqrt((X-x2)**2 + (Y-y2)**2)
r2[r2 < 0.15] = 0.15
Bx_2 = -(Y-y2)/((X-x2)**2 + (Y-y2)**2)
By_2 = (X-x2)/((X-x2)**2 + (Y-y2)**2)

Bx = Bx_1 + Bx_2
By = By_1 + By_2
B = np.sqrt(Bx**2 + By**2)

plt.figure(figsize=(7, 7))
plt.streamplot(X, Y, Bx, By, color=np.log(B), cmap='viridis', density=1.5)
plt.plot(x1, y1, 'ro', markersize=10, label='Current +I')
plt.plot(x2, y2, 'bo', markersize=10, label='Current -I')

plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.title("The Magnetic Field Created by Two Parallel Currents")
plt.axis('equal')
plt.show()
