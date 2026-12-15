#Damped Harmonic Oscillators
class DampedOscillator:
    def __init__(self, x, v, k, gamma, m=1.0):
        self.x = x
        self.v = v
        self.k = k
        self.gamma = gamma
        self.m = m

    def step(self, dt):
        a = (-self.k * self.x - self.gamma * self.v) / self.m
        self.v += a * dt
        self.x += self.v * dt

    def total_energy(self):
        return 0.5 * self.m * (self.v ** 2) + 0.5 * self.k * (self.x ** 2)


oscillators = [
    DampedOscillator(2.0, 0.0, 1.0, 0.1, 1.0),
    DampedOscillator(0.0, 3.0, 2.0, 0.5, 1.0),
    DampedOscillator(-1.5, -1.0, 1.5, 0.0, 2.0)
]

dt = 0.01
first_below_step = None

for step in range(1, 101):
    total_E = 0.0
    for osc in oscillators:
        osc.step(dt)
        total_E += osc.total_energy()

    if first_below_step is None and total_E < 5.0:
        first_below_step = step

for i, osc in enumerate(oscillators, start=1):
    print(f"振動子{i}: 最終位置 = {osc.x:.4f}, 最終エネルギー = {osc.total_energy():.4f}")

if first_below_step is not None:
    print(f"エネルギー総和が5.0を下回った最初のステップ: {first_below_step}")
else:
    print("一度も下回りませんでした")