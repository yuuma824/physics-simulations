import numpy as np
import matplotlib.pyplot as plt

N = 1000
x = np.linspace(-5, 5, N)
dx = x[1] - x[0]

V = 0.5 * x**2

main_diag = 1.0 / (dx**2) + V
off_diag = -0.5 / (dx**2) * np.ones(N - 1)
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

E, psi = np.linalg.eigh(H)

plt.figure(figsize=(8, 5))

plt.plot(x, psi[:, 0], label=f"Ground State (n=0, E={E[0]:.2f})")
plt.plot(x, psi[:, 1], label=f"1st Excited State (n=1, E={E[1]:.2f})")
plt.plot(x, psi[:, 2], label=f"2nd Excited State (n=2, E={E[2]:.2f})")

plt.xlabel("Position x")
plt.ylabel("Wavefunction psi(x)")
plt.title("Quantum Harmonic Oscillator")
plt.legend()
plt.grid()
plt.show()