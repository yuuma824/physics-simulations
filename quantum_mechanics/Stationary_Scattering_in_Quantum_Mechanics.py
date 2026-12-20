#Stationary_Scattering_in_Quantum_Mechanics
#平面波と球面波の干渉,確率流密度ベクトル
# hbar = m = 1
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 12
plt.rcParams["xtick.direction"] = "in"
plt.rcParams['font.family'] = 'Meiryo'
plt.rcParams['axes.unicode_minus'] = False

k = 4
step = 20
delta_0 = np.pi / 2.5

x = np.linspace(-6, 6, 300)
z = np.linspace(-6, 12, 400)
X, Z = np.meshgrid(x, z)
dx = x[1] - x[0]
dz = z[1] - z[0]

R = np.sqrt(X**2 + Z**2)
R[R < 0.4] = 0.4#下限設ける

f = np.exp(1j * delta_0) * np.sin(delta_0)/k

psi_inc = np.exp(1j * k * Z)
psi_sc = f * np.exp(1j * k * R) / R
psi_tot = psi_inc + psi_sc

prob_density = np.abs(psi_tot)**2

dpsi_dz, dpsi_dx = np.gradient(psi_tot, dz, dx)
j_z = np.imag(np.conj(psi_tot)*dpsi_dz)
j_x = np.imag(np.conj(psi_tot)*dpsi_dx)

j_x_plot = np.where(R < 0.6, np.nan, j_x)
j_z_plot = np.where(R < 0.6, np.nan, j_z)

sigma_total = 4 * np.pi * np.abs(f)**2
sigma_optical = (4 * np.pi / k) * np.imag(f)
print(f"全散乱断面積 = {sigma_total:.6f}")
print(f"光学定理       = {sigma_optical:.6f}")


fig, axes = plt.subplots(1, 2, figsize = (10, 6.5))

im1 = axes[0].pcolormesh(X, Z, np.real(psi_tot), cmap='RdBu_r', shading='auto', vmin=-1.8, vmax=1.8)
axes[0].set(xlabel="x", ylabel="z", title=r"Wave Amplitude $\mathrm{Re}(\psi)$")
axes[0].set_aspect('equal')
axes[0].plot(0, 0, 'ko', markersize=5)
fig.colorbar(im1, ax = axes[0], label="Amplitude")

im2 = axes[1].pcolormesh(X, Z, prob_density, cmap='viridis', vmax=1.7, vmin = 0.3, shading='auto')
axes[1].set(xlabel="x", ylabel="z", title=r"Probability Density $|\psi|^2$")
axes[1].set_aspect('equal')
axes[1].plot(0, 0, 'ro', markersize=5, zorder=5)
fig.colorbar(im2, ax= axes[1], label= "Wave Intensity")
axes[1].quiver(
    X[::step, ::step], Z[::step, ::step],
    j_x_plot[::step, ::step], j_z_plot[::step, ::step],
    color='white', scale=55
)

fig.tight_layout()
plt.show()
