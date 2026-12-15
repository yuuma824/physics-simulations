import numpy as np#Waveform_of_Damped_Oscillation
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 500)
x = np.exp(-0.3*t)*np.cos(2*np.pi*t)

plt.plot(t,x,label="x(t)")
plt.xlabel("t")
plt.ylabel("x")
plt.title("Waveform of Damped Oscillation")
plt.legend()
plt.grid()
plt.show()

