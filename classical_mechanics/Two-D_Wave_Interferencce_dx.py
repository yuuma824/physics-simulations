import numpy as np #Two-D_Wave_Interferencce_dx
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Meiryo'

k = 3.0
step = 20

(x1, y1) = (-2.0, 0.0)
(x2, y2) = (2.0, 0.0)

x = np.linspace(-8, 8, 400)
y = np.linspace(-8, 8, 400)
X,Y  = np.meshgrid(x, y)
dx = x[1] - x[0]
dy = y[1] - y[0]

R1 = np.sqrt((X - x1)**2 + (Y - y1)**2)
R1[R1 < 0.3] = 0.3

R2 = np.sqrt((X - x2)**2 + (Y - y2)**2)
R2[R2 < 0.3] = 0.3

psi1 = np.exp(1j * k * R1) / np.sqrt(R1)
psi2 = np.exp(1j * k * R2) / np.sqrt(R2)
psi_tot = psi1 + psi2

intensity = np.abs(psi_tot)**2

dpsi_dy, dpsi_dx = np.gradient(psi_tot, dy, dx)
j_x = np.imag(np.conj(psi_tot)* dpsi_dx)
j_y = np.imag(np.conj(psi_tot)* dpsi_dy)

fig, (ax1, ax2) = plt.subplots(1,2, figsize = (12,5))

im1 = ax1.pcolormesh(X, Y, np.real(psi_tot), cmap='RdBu_r', shading='auto')
ax1.set(xlabel="x", ylabel="y", title="Wave Amplitude (Real)")
ax1.set_aspect('equal')
fig.colorbar(im1, ax = ax1, label="Amplitude")

im2 = ax2.pcolormesh(X, Y, intensity, cmap='viridis', vmax=2.0, shading='auto')
ax2.set(xlabel="x", ylabel="y", title="Wave Intensity")
ax2.set_aspect('equal')
fig.colorbar(im2, ax= ax2, label= "Wave Intensity")
ax2.quiver(X[::step, ::step], Y[::step, ::step], j_x[::step, ::step], j_y[::step, ::step], color='white', scale=10)


plt.show()


