import numpy as np #Electric_Dipole_Potential
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y) 

q1, x1, y1 = 1.0, -1.0, 0.0 
q2, x2, y2 = -1.0, 1.0, 0.0 


r1=np.sqrt((X-x1)**2 + (Y-y1)**2)
v1=q1 / r1

r2=np.sqrt((X-x2)**2 + (Y-y2)**2)
v2=q2 / r2


V=v1+v2

V = np.clip(V, -5, 5) 


plt.figure(figsize=(6, 6))
plt.colorbar(plt.contourf(X, Y, V, levels=50, cmap='RdBu_r'), label='Electric Potential V') 

plt.plot(x1, y1, 'ro', label='+q') 
plt.plot(x2, y2, 'bo', label='-q') 
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Electric Potential of a Dipole")
plt.legend()
plt.gca().set_aspect('equal')
plt.show()