import numpy as np #Steady-state_scattering
import matplotlib.pyplot as plt

k = 4.0                    
delta_0 = np.pi / 2.5      

f = (1.0 / k) * np.exp(1j * delta_0) * np.sin(delta_0)

z = np.linspace(-6, 12, 400)
x = np.linspace(-6, 6, 300)
Z, X = np.meshgrid(z, x)

R = np.sqrt(X**2 + Z**2)
R_safe = np.maximum(R, 0.4)

psi_inc = np.exp(1j * k * Z)                  
psi_sc  = f * np.exp(1j * k * R_safe) / R_safe 
psi_tot = psi_inc + psi_sc                     

prob_density = np.abs(psi_tot)**2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

im1 = ax1.pcolormesh(Z, X, np.real(psi_tot), cmap='RdBu_r', vmin=-1.8, vmax=1.8, shading='auto')
ax1.plot(0, 0, 'ko', markersize=8, label='Target V(r)')
ax1.set(xlabel='z (Incident direction)', ylabel='x', title='Wavefunction Re[ψ(r)]')
ax1.set_aspect('equal')
ax1.legend(loc='upper left')
fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

im2 = ax2.pcolormesh(Z, X, prob_density, cmap='viridis', vmin=0.3, vmax=1.7, shading='auto')
ax2.plot(0, 0, 'ro', markersize=8, label='Target V(r)')
ax2.set(xlabel='z (Incident direction)', ylabel='x', title='Probability Density |ψ(r)|² (Forward Shadow)')
ax2.set_aspect('equal')
ax2.legend(loc='upper left')
fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

plt.tight_layout()
plt.show()

sigma_total = 4 * np.pi * np.abs(f)**2
sigma_optical = (4 * np.pi / k) * np.imag(f)
print(f"全散乱断面積 σ (積分値)   : {sigma_total:.6f}")
print(f"光学定理 (4π/k)Im[f(0)]   : {sigma_optical:.6f}")