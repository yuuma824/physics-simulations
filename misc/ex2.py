k = 100 #Elastic Potential Energy Calculation
displacements = [0.1, -0.25, 0.05, 0.3, -0.15]
over_limit_list = []

def calc_elastic_energy(x, k):
    return k*(x**2)/2

for x in displacements:
    U = calc_elastic_energy(x, k)
    
    if U >= 2:
        over_limit_list.append(U)

print(over_limit_list)
print(sum(over_limit_list)/len(over_limit_list))