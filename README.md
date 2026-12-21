# Physics Simulations（物理シミュレーション）

大学で学んだ物理現象を Python を用いて数値計算・可視化するためのコード集です。  
熱力学・統計力学、解析力学、古典力学、電磁気学、量子力学の5分野ごとに整理しています。

## 📂 ディレクトリ構成

### 1. Thermodynamics and Statistical Mechanics（熱力学・統計力学）
`Thermodynamics_and_Statistical_Mechanics/`
* `Wiener_processand_probability_density.py` : 連続時間の1次元ブラウン運動（ウィーナー過程）のMSD検証と確率密度分布
* `1d_random_walk_diffusion_and_msd.py` : 1次元ランダムウォークの拡散と平均二乗変位（MSD）の数値実験
* `2D_IsingModel_comparison.py` : 2次元イジングモデルの高温・低温状態におけるスピン配列の比較
* `2D_IsingModel.py` / `The_Metropolis_Method_...py` : メトロポリス法によるイジングモデルの相転移・磁化シミュレーション
* `Ising_Model_Cooling_...py` : イジングモデルの冷却過程シミュレーション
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
* `Three-body_problem.py` : 三体問題の軌道シミュレーション
* `Elliptical_Orbits_of_Planets_Due_to_Universal_Gravitation.py` : 万有引力による惑星の楕円軌道シミュレーション
* `2D_Projectile_Motion_with_Air_Resistance.py` : 空気抵抗を考慮した斜方投射の軌道計算
* `Nonlinear_Pendulum_...py` / `Damped_Pendulum.py` : 非線形振り子・減衰振り子の運動解析
* `Damped_Harmonic_Oscillator_and_Energy_Dissipation.py` / `Waveform_of_Damped_Harmonic_Oscillator.py` : 減衰調和振動子の波形とエネルギー散逸

### 4. Electromagnetism（電磁気学）
`electromagnetism/`
* `Drift_motion_in_an_orthogonal_electromagnetic_field.py` : 直交電磁場中における荷電粒子の $E \times B$ ドリフト運動（3D可視化）
* `The_Magnetic_Field_Created_by_Two_Parallel_Currents.py` : 2本の平行電流が作る磁場・磁力線の可視化
* `Helical_Motion_Charged_Particle.py` : 磁場中における荷電粒子の3次元螺旋運動
* `Wien_Filter.py` : ウィーンフィルター（速度選択器）内の荷電粒子軌道
* `Electric_Dipole_Potent...py` : 電気双極子が作る電場・電位分布

### 5. Quantum Mechanics（量子力学）
`quantum_mechanics/`
* `Stationary_Scattering_in_Quantum_Mechanics.py` : 平面波と球面波の干渉による定常散乱シミュレーション（確率密度・光学定理の検証）
* `Double-Well_Potential_via_Finite_Difference_Method.py` : 有限差分法による二重井戸型ポテンシャルの固有状態とトンネル効果の可視化
* `1D_TISE_in_Asymmetric_Potential_via_FDM.py` : 有限差分法による非対称二重井戸ポテンシャルの1次元定常シュレーディンガー方程式
* `harmonic.py` / `finite_well_simulation.py` : 量子調和振動子および有限井戸型ポテンシャルの波動関数

*(※ `misc/` フォルダには学習中の練習用スクリプトやメモを格納しています)*

---

## 📊 実行結果サンプル

代表的なシミュレーションの実行結果です。

### 1. 2次元イジングモデルの温度比較・冷却アニメーション（2D Ising Model）
高温（常磁性相）と低温（強磁性相）におけるスピン配列の自発的秩序化の比較、および高温（ $T = 4.00$ ）から冷却して相転移・磁区が形成される過程のアニメーションです。  

* 温度比較：`Thermodynamics_and_Statistical_Mechanics/2D_IsingModel_comparison.py`
![2D Ising Model Comparison](images/2D_IsingModel_comparison.png)

* 冷却アニメーション：`Thermodynamics_and_Statistical_Mechanics/Ising_Model_Cooling_Animation.py`
![Ising Model Cooling](images/ising_model.gif)
### 2. ウィーナー過程と確率密度分布（Wiener Process & Probability Density）
連続時間の1次元ブラウン運動における平均二乗変位（MSD）の時間発展と、最終時刻の位置分布および理論ガウス分布との比較です。  
`Thermodynamics_and_Statistical_Mechanics/Wiener_processand_probability_density.py`
![Wiener Process and Probability Density](images/Wiener_processand_probability_density.png)

### 3. 2次元波動の干渉 3D可視化（2D Wave Interference 3D）
2つの波源から広がる波の重ね合わせと干渉縞の3次元プロットです。  
`classical_mechanics/Two-D_Wave_Interference_3D.py`
![2D Wave Interference 3D](images/Two-D_Wave_Interference_3D.png)

### 4. 直交電磁場中のドリフト運動（E×B Drift Motion）
互いに直交する電場と磁場の中を運動する荷電粒子の3次元ドリフト軌道です。  
`electromagnetism/Drift_motion_in_an_orthogonal_electromagnetic_field.py`
![Drift Motion](images/Drift_motion_in_an_orthogonal_electromagnetic_field.png)

### 5. 二重井戸型ポテンシャルと量子トンネル効果（Double-Well Potential）
有限差分法でハミルトニアンを対角化して求めた、二重井戸ポテンシャル中の波動関数とエネルギー準位です。  
`quantum_mechanics/Double-Well_Potential_via_Finite_Difference_Method.py`
![Double-Well Potential](images/Double-Well_Potential_via_Finite_Difference_Method.png)

### 6. 量子力学の定常散乱（Stationary Scattering）
入射平面波と散乱球面波の重ね合わせによる干渉パターンおよび確率密度分布の可視化です。  
`quantum_mechanics/Stationary_Scattering_in_Quantum_Mechanics.py`
![Stationary Scattering](images/Stationary_Scattering_in_Quantum_Mechanics.png)

---

## 🛠 使用環境・要件（Requirements）

* **Python**: 3.14

数値計算およびグラフ描画には以下のライブラリを使用しています。

```bash
pip install numpy matplotlib scipy