plt.axis('equal') の代わりに plt.gca().set_aspect('equal')
r2[r2 < 0.15] = 0.15




plt.rcParams['font.family'] = 'Meiryo' 日本語対応

A[条件式] = 置き換える値

# ① 変化率（微分）を返す関数を定義する
def ode_func(t, state):
    x, v = state          # 今の状態（1次元配列）を分解して取り出す
    dxdt = v
    dvdt = -k * x
    return [dxdt, dvdt]   # 必ず「state と同じ順番」で微分のリストを返す

# ② 初期状態（t = t_start のときの state）を1次元リストで用意する
initial_state = [1.0, 0.0]

# ③ 記録したい時刻の1次元配列を用意する
t_eval = np.linspace(0, 10, 500)

# ④ ソルバーを実行し、結果オブジェクトを sol に受け取る
sol = solve_ivp(ode_func, [0, 10], initial_state, t_eval=t_eval)

2Dでは pcolormesh(X, Y, データ) でしたが、3Dでは plot_surface(X, Y, Z) を使います。

1. fig, ax = plt.subplots(subplot_kw={'projection': '3d'}) （3Dの枠を作る）
2. surf = ax.plot_surface(X, Y, Z, cmap='...', edgecolor='none') （立体を描く）
3. fig.colorbar(surf, ax=ax, shrink=0.5) （カラーバーをつける）
4. plt.show() 