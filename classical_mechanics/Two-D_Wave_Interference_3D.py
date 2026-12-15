import numpy as np  # Two-D_Wave_Interference (3D)
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Meiryo'

k = 3.0
(x1, y1) = (-2.0, 0.0)
(x2, y2) = (2.0, 0.0)

x = np.linspace(-8, 8, 400)
y = np.linspace(-8, 8, 400)
X, Y = np.meshgrid(x, y)

R1 = np.sqrt((X - x1)**2 + (Y - y1)**2)
R1[R1 < 0.3] = 0.3

R2 = np.sqrt((X - x2)**2 + (Y - y2)**2)
R2[R2 < 0.3] = 0.3

psi1 = np.exp(1j * k * R1) / np.sqrt(R1)
psi2 = np.exp(1j * k * R2) / np.sqrt(R2)
psi_tot = psi1 + psi2

intensity = np.abs(psi_tot)**2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), subplot_kw={'projection': '3d'})

surf1 = ax1.plot_surface(X, Y, np.real(psi_tot), cmap='RdBu_r', edgecolor='none')
ax1.set(xlabel="x", ylabel="y", zlabel="Amplitude", title="Wave Amplitude (Real)")
fig.colorbar(surf1, ax=ax1, shrink=0.5, pad=0.1, label="Amplitude")

surf2 = ax2.plot_surface(X, Y, intensity, cmap='viridis', vmax=2.0, edgecolor='none')
ax2.set(xlabel="x", ylabel="y", zlabel="Intensity", title="Wave Intensity", zlim=(0, 3.0))
fig.colorbar(surf2, ax=ax2, shrink=0.5, pad=0.1, label="Wave Intensity")

plt.tight_layout()
plt.show()
