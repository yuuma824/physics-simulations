# 速度自己相関関数（VACF）とグリーン・久保公式の検証
# Green_&_Kubo_Official_Verification

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 12
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(seed = 42)

M = 10000
dt = 0.01
T = 12.0
N = round(T/dt)
m = 1.0
gamma = 1.0
kBT = 1.0
v0 = 0

eta= rng.normal(0.0, 1.0, size = (M, N))
fig, axes = plt.subplots(1, 2, figsize = (12, 5))

