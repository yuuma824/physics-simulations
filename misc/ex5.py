#Particle Motion with Boundary Reflection
class Particle:
    
    def __init__(self, x, v, m=1.0):
        self.x = x  
        self.v = v  
        self.m = m

    def move(self, dt):
        self.x += self.v * dt

        if self.x < 0.0 :
            self.v *= -1
            self.x = -self.x

        elif self.x > 10.0:
            self.x = 10-(self.x-10.0)
            self.v *= -1

    def kinetic_energy(self):
        return self.m*(self.v**2)/2


p1 = Particle(8.0, 3.0, 2.0)
dt = 0.5

for i in range(5):
    p1.move(dt)

    print(f"ステップ数: {i+1}, 位置: {p1.x}, 速度: {p1.v}, 運動エネルギー: {p1.kinetic_energy()}")