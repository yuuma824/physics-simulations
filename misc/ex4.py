myu=1.0 #Spin Relaxation in a Local Magnetic Field
total_energy = 0
relaxed_spins = {}

spins = {
    "site_1": (1, 0.5),    # スピン,局所磁場
    "site_2": (-1, 1.2),
    "site_3": (1, -0.8)
}

for name, (s, h) in spins.items():
    E = -myu * s * h
    total_energy += E

    if E > 0:      # s * h < 0 と同じ意味（高エネルギー状態なら反転）
        s_new = -s
    else:
        s_new = s

    relaxed_spins[name] = (s_new, h)



print(relaxed_spins)
print(total_energy )