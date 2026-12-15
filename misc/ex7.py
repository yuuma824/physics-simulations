import numpy as np
import matplotlib.pyplot as plt

a = np.array([10, 20, 30])
M = np.diag(a)

N = 4
main_diag = np.ones(N)*2
off_diag = np.ones(N - 1)*(-1)

H = np.diag(main_diag) + np.diag(off_diag, k = -1) + np.diag(off_diag, k=1)

print(M)
print(f"固有値は{np.linalg.eigh(M)}です")


