m = 2 #Kinetic Energy Calculation
velocities = [1.5, -2.0, 0.0, 3.5, -1.0]
high_energy_list = []

def calc_kinetic_energy(v,m):
    return m*(v**2)/2

for v in velocities:
    K = calc_kinetic_energy(v,m)
    if K >= 4.0 :
     high_energy_list.append(K)

print(sum(high_energy_list))
print(high_energy_list)

