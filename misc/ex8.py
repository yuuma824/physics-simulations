import matplotlib.pyplot as plt
import numpy as np


Z, X = np.meshgrid(np.linspace(-3, 3, 50), np.linspace(-3, 3, 50))
val = np.sin(Z) * np.cos(X)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.pcolormesh(Z, X, val, cmap='RdBu_r', shading='auto')
ax2.pcolormesh(Z, X, -val, cmap='RdBu_r', shading='auto')

plt.show()
