import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================================
# パラメータ設定
# ==========================================
# 空間グリッドの設定
x_min, x_max = -10, 10
num_points = 1000
x = np.linspace(x_min, x_max, num_points)

# 時間設定
t_max = 20  # シミュレーション時間
dt = 0.05   # 時間刻み
times = np.arange(0, t_max, dt)

# コヒーレント状態のパラメータ（複素数 α）
# 実部が初期位置、虚部が初期運動量に関係します。
# ここでは初期位置を少し離し、初速度0の状態にします。
alpha_0 = 3.0 + 0.0j  

# ==========================================
# 関数の定義
# ==========================================
def potential(x):
    """調和振動子のポテンシャル V(x) = 1/2 * x^2"""
    return 0.5 * x**2

def coherent_probability_density(x, t, alpha_0):
    """
    時刻 t におけるコヒーレント状態の確率密度 |ψ(x,t)|^2 を計算する。
    (単位系: ħ=1, m=1, ω=1)
    """
    # 時刻 t における複素パラメータ α(t)
    # α(t) は複素平面上を円運動します。
    alpha_t = alpha_0 * np.exp(-1j * t)
    
    # 波束の中心位置（位置の期待値） <x>(t) = sqrt(2) * Re(α(t))
    x_center = np.sqrt(2) * np.real(alpha_t)
    
    # 確率密度は、x_center を中心とするガウス分布（正規分布）になります。
    # 幅は常に一定です。
    density = (1 / np.sqrt(np.pi)) * np.exp(- (x - x_center)**2)
    
    return density, x_center

# ==========================================
# アニメーションの準備
# ==========================================
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(x_min, x_max)
ax.set_ylim(0, 1.2)  # 確率密度が見やすい範囲
ax.set_xlabel("Position x")
ax.set_ylabel("Probability Density |ψ|² / Potential V")
ax.set_title("Simulation of a Quantum Coherent State")
ax.grid(True)

# ポテンシャルのプロット（背景として表示）
# スケールを合わせるため適当に縮小して表示
ax.plot(x, potential(x) / 10, 'k--', label='Potential V(x) (scaled)', alpha=0.5)

# 初期状態のプロット
density_line, = ax.plot([], [], 'b-', linewidth=2, label='Probability Density |ψ|²')
center_point, = ax.plot([], [], 'ro', label='Center <x>')
time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes)

ax.legend(loc='upper right')

# ==========================================
# アニメーション更新関数
# ==========================================
def animate(frame_idx):
    t = times[frame_idx]
    
    # 現在の時刻での確率密度と中心位置を計算
    density, x_c = coherent_probability_density(x, t, alpha_0)
    
    # グラフのデータを更新
    density_line.set_data(x, density)
    center_point.set_data([x_c], [coherent_probability_density(x_c, t, alpha_0)[0]])
    time_text.set_text(f'Time = {t:.2f}')
    
    return density_line, center_point, time_text

# ==========================================
# アニメーション実行と表示
# ==========================================
# intervalはフレーム間のミリ秒
anim = FuncAnimation(fig, animate, frames=len(times), interval=30, blit=True)

plt.show()

# アニメーションを保存したい場合は、下のコメントアウトを外してください。
# (ffmpegなどが必要です)
# anim.save('coherent_state.mp4', writer='ffmpeg', fps=30)