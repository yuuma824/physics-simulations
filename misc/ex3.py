dt = 0.1 #Particle Motion and Kinetic Energy
m = 1
updated_particles = {}
K = 0
particles = {
    "particle_A": (0.0, 2.0),   #位置,速度
    "particle_B": (1.5, -1.0),
    "particle_C": (-2.0, 3.0)
}

for name,(x,v) in particles.items():
    x_new = x + v*dt
    K += m*(v**2)/2
    updated_particles[name]=(x_new,v)

print(updated_particles)
print(K)