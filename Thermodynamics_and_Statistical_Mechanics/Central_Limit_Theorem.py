import numpy as np
import matplotlib.pyplot as plt

N_people = 1000
N_steps = 500

steps = np.random.choice([1, -1], size=(N_people, N_steps))

final_positions = np.sum(steps, axis=1)#行ごとの和

plt.hist(final_positions, bins=30, density=True, color='skyblue', edgecolor='black')

plt.title("Distribution of 10,000 Random Walkers")
plt.xlabel("Final Position")
plt.ylabel("Probability Density")
plt.grid(True)
plt.show()