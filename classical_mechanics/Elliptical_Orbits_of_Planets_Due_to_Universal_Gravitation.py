import numpy as np #Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation 
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

GM = 1
x0, y0, vx0, vy0 = 1.0, 0.0, 0.0, 0.8

t = np.arange(0, 15.0, 0.01)

def Orbit(t,state):
    x, y, vx, vy = state
    r = (x**2 + y**2)**(0.5)
    ax = -GM*x/(r**3)
    ay = -GM*y/(r**3)
    return([vx, vy, ax, ay])

ini_state = [x0, y0, vx0, vy0]
     
sol = solve_ivp(Orbit, [0, 15.0], ini_state, t_eval = t,rtol=1e-8, atol=1e-10)

plt.plot(sol.y[0],sol.y[1],label = "Planetary Orbits")
plt.plot(0, 0, 'ro', label="Sun")
plt.plot(0.56, 0, 'gx', label="Second Focus")
plt.xlabel("x")
plt.ylabel("y")
plt.axis('equal')
plt.title("Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation")
plt.legend(loc='upper right')
plt.grid()
plt.show()
