# Physics Simulations（物理シミュレーション）

大学で学んだ物理現象を Python を用いて数値計算・可視化するためのコード集です。
熱力学・統計力学、解析力学、古典力学、電磁気学、量子力学の5分野ごとに整理しています。

## 📂 ディレクトリ構成

### 1. Thermodynamics and Statistical Mechanics（熱力学・統計力学）
`Thermodynamics_and_Statistical_Mechanics/`
* `2D_Ising_model.py` : 2次元イジングモデルの相転移・磁化シミュレーション
* `Ising_Model_Cooling_Animation.py` : イジングモデルの冷却過程のアニメーション可視化
* `Central_Limit_Theorem.py` : 中心極限定理の数値実験と分布の可視化
* `One-Dimensional_Random_Walk.py` : 1次元ランダムウォークの軌道と拡散のシミュレーション
* `P-V_graph.py` : 理想気体・熱力学過程における P-V 図の描画

### 2. Analytical Mechanics（解析力学）
`analytical_mechanics/`
* `Infinitesimal_Rotation.py` : 微小回転の性質と変換のシミュレーション
* `The_Principle_of_Virtual_Work.py` : 仮想仕事の原理を用いたつり合いの解析

### 3. Classical Mechanics（古典力学）
`classical_mechanics/`
* `Three-body_problem.py` : 万有引力による三体問題の軌道シミュレーション
* `planetary_orbit_simulation.py` : 惑星の楕円軌道運動の数値計算
* `double_pendulum.py` : カオス挙動を示す二重振り子のシミュレーション
* `simple_pendulum.py` : 単振り子の運動方程式の数値解法
* `damped_oscillation.py` : 減衰振動の波形と挙動の可視化
* `oblique_projection.py` : 空気抵抗を考慮した斜方投射の軌道計算

### 4. Electromagnetism（電磁気学）
`electromagnetism/`
* `Droude_model.py` : ドルーデモデルによる金属中の電子運動・電気伝導のシミュレーション
* `electric_dipole.py` : 電気双極子が作る電場・電位分布の可視化

### 5. Quantum Mechanics（量子力学）
`quantum_mechanics/`
* `harmonic.py` / `harmonic2.py` : 量子調和振動子のエネルギー固有値と波動関数の計算
* `infinite_well.py` : 1次元無限井戸型ポテンシャル中の粒子の波動関数
* `finite_well_simulation.py` : 1次元有限井戸型ポテンシャルにおける束縛状態・染み出しの可視化
* `coherent_state.py` : コヒーレント状態の時間発展シミュレーション
* `Psi_Squared_Visualizer.py` : 波動関数の確率密度 $|\Psi|^2$ の可視化

---

## 📊 実行結果サンプル

### 1. 2次元イジングモデル（2D Ising Model）
`Thermodynamics_and_Statistical_Mechanics/2D_Ising_model.py` の実行結果です。
![2D Ising Model](images/2D_Ising_Model.png)

### 2. 熱力学過程の P-V 図（P-V Graph）
`Thermodynamics_and_Statistical_Mechanics/P-V_graph.py` の実行結果です。
![P-V Graph](images/P-V_graph.png)

### 3. 仮想仕事の原理（The Principle of Virtual Work）
`analytical_mechanics/The_Principle_of_Virtual_Work.py` の実行結果です。
![The Principle of Virtual Work](images/The_Principle_of_Virtual_Work.png)

### 4. 空気抵抗のある斜方投射（Oblique Projection）
`classical_mechanics/oblique_projection.py` の実行結果です。
![Oblique Projection](images/oblique_projection_result.png)

### 5. ドルーデモデル（Drude Model）
`electromagnetism/Droude_model.py` の実行結果です。
![Drude Model](images/Droude_model.png)

### 6. 量子調和振動子（Quantum Harmonic Oscillator）
`quantum_mechanics/harmonic.py` の実行結果です。
![Quantum Harmonic Oscillator](images/harmonic_result.png)

### 7. 1次元有限井戸型ポテンシャル（Finite Potential Well）
`quantum_mechanics/finite_well_simulation.py` の実行結果です。
![Finite Potential Well](images/finite_well_simulation.png)


---

## 🛠 使用環境・要件（Requirements）

* Python 3.x

シミュレーションおよびグラフ描画の実行には、以下のライブラリを使用しています。
```bash
pip install numpy matplotlib scipy
```
