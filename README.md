# Physics Simulations（物理シミュレーション）

大学で学んだ物理現象を Python を用いて数値計算・可視化するためのコード集です。  
熱力学・統計力学、解析力学、古典力学、電磁気学、量子力学の5分野ごとに整理しています。

## 📂 ディレクトリ構成

### 1. Thermodynamics and Statistical Mechanics（熱力学・統計力学）
`Thermodynamics_and_Statistical_Mechanics/`
* `2D_IsingModel_comparison.py` : 2次元イジングモデルの高温・低温状態におけるスピン配列の比較
* `2D_IsingModel.py` / `The_Metropolis_Method_...py` : メトロポリス法によるイジングモデルの相転移・磁化シミュレーション
* `2D_Majority_Vote.py` / `2D_Majority_Vote_Ani...py` : 2次元多数決モデルのダイナミクスとアニメーション
* `Central_Limit_Theorem.py` : 中心極限定理の数値実験と確率分布の可視化
* `1D_Random_Walk.py` : 1次元ランダムウォークの軌道と拡散シミュレーション

### 2. Analytical Mechanics（解析力学）
`analytical_mechanics/`
* `Double_Pendulum_...py` / `Simulation_of_a_Dou...py` : ラグランジュの運動方程式を用いた二重振り子のカオス挙動解析
* `The_Principle_of_Virtual_Work.py` : 仮想仕事の原理を用いたつり合いの解析

### 3. Classical Mechanics（古典力学）
`classical_mechanics/`
* `Two-D_Wave_Interference.py` / `Two-D_Wave_Interference_3D.py` : 2次元波動の干渉パターンと3D強度分布
* `Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation.py` : 万有引力による惑星の楕円軌道シミュレーション
* `2D_Projectile_Motion_with_Air_Resistance.py` : 空気抵抗を考慮した斜方投射の軌道計算
* `Nonlinear_Pendulum_...py` / `Damped_Pendulum.py` : 非線形振り子・減衰振り子の運動解析
* `Waveform_of_Damped_Harmonic_Oscillator.py` : 減衰調和振動子の波形とエネルギー散逸

### 4. Electromagnetism（電磁気学）
`electromagnetism/`
* `The_Magnetic_Field_Created_by_Two_Parallel_Currents.py` : 2本の平行電流が作る磁場・磁力線の可視化
* `Helical_Motion_Charged_Particle.py` : 磁場中における荷電粒子の3次元螺旋運動
* `Wien_Filter.py` : ウィーンフィルター（速度選択器）内の荷電粒子軌道
* `Electric_Dipole_Potent...py` : 電気双極子が作る電場・電位分布

### 5. Quantum Mechanics（量子力学）
`quantum_mechanics/`
* `Double-Well_Potential_via_Finite_Difference_Method.py` : 有限差分法による二重井戸型ポテンシャルの固有状態とトンネル効果の可視化
* `harmonic.py` / `finite_well_simulation.py` : 量子調和振動子および有限井戸型ポテンシャルの波動関数

*(※ `misc/` フォルダには学習中の練習用スクリプトやメモを格納しています)*

---

## 📊 実行結果サンプル

代表的なシミュレーションの実行結果です。

### 1. 2次元イジングモデルの温度比較（2D Ising Model Comparison）
高温（常磁性相）と低温（強磁性相）におけるスピン配列の自発的秩序化の比較です。  
`Thermodynamics_and_Statistical_Mechanics/2D_IsingModel_comparison.py`
![2D Ising Model Comparison](images/2D_IsingModel_comparison.png)

### 2. 2次元波動の干渉 3D可視化（2D Wave Interference 3D）
2つの波源から広がる波の重ね合わせと干渉縞の3次元プロットです。  
`classical_mechanics/Two-D_Wave_Interference_3D.png`
![2D Wave Interference 3D](images/Two-D_Wave_Interference_3D.png)

### 3. 平行電流が作る磁場（Magnetic Field by Two Parallel Currents）
2本の平行導線に流れる電流が周囲に形成する磁場ベクトルと磁力線の分布です。  
`electromagnetism/The_Magnetic_Field_Created_by_Two_Parallel_Currents.py`
![Magnetic Field](images/The_Magnetic_Field_Created_by_Two_Parallel_Currents.png)

### 4. 二重井戸型ポテンシャルと量子トンネル効果（Double-Well Potential）
有限差分法でハミルトニアンを対角化して求めた、二重井戸ポテンシャル中の波動関数とエネルギー準位です。  
`quantum_mechanics/Double-Well_Potential_via_Finite_Difference_Method.py`
![Double-Well Potential](images/Double-Well_Potential_via_Finite_Difference_Method.png)

### 5. 万有引力による惑星の楕円軌道（Elliptical Orbits of Planets）
中心力場における惑星の楕円軌道運動の数値シミュレーション結果です。  
`classical_mechanics/Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation.py`
![Elliptical Orbits](images/Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation.png)

---

## 🛠 使用環境・要件（Requirements）

* **Python**: 3.14

数値計算およびグラフ描画には以下のライブラリを使用しています。

```bash
pip install numpy matplotlib scipy
