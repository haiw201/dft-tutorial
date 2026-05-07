# DFT计算实战案例分析完整教程

**版本**: v1.0
**更新日期**: 2026-05-06

---

## 一、概述

### 1.1 本课目标

本课通过四个完整的实战案例，综合运用前十四课所学的 DFT 理论知识和技术方法，帮助读者建立系统的 DFT 科研能力。

### 1.2 四个案例概览

| 案例 | 材料 | 类型 | 核心内容 |
|------|------|------|---------|
| 案例一 | Cu | 金属 | 结构优化与态密度 |
| 案例二 | Si | 半导体 | 能带结构计算 |
| 案例三 | TiO2 | 氧化物 | 表面计算 |
| 案例四 | Bi2Te3 | 热电材料 | 热电性质综合分析 |

---

## 二、案例一：Cu 金属结构优化

### 2.1 研究背景

**Cu（铜）** 是最典型的金属材料，具有以下特点：
- 面心立方（FCC）结构
- 良好的导电性和导热性
- 实验晶格常数：a = 3.615 Å
- 常作为金属计算的 benchmark

### 2.2 计算流程

```
结构优化 → 态密度计算 → 结果分析
```

### 2.3 输入文件

**POSCAR（Cu FCC 结构）**：
```vasp
Cu
3.6
0.0 0.5 0.5
0.5 0.0 0.5
0.5 0.5 0.0
Cu
1
Direct
0.0 0.0 0.0
```

**INCAR（结构优化）**：
```vasp
SYSTEM = Cu_relax
ENCUT = 400
ENCUTGWS = 0
EDIFF = 1E-5
EDIFFG = -0.01
IBRION = 2
ISIF = 3
NSW = 100
ISMEAR = 1
SIGMA = 0.1
LREAL = .FALSE.
```

**KPOINTS**：
```vasp
Monkhorst-Pack
11 11 11
0
```

### 2.4 关键参数说明

| 参数 | 值 | 说明 |
|------|-----|------|
| ISMEAR | 1 | Methfessel-Paxton 方法（金属必需） |
| SIGMA | 0.1 | 展宽值 |
| ISIF | 3 | 优化离子位置和晶胞形状 |
| IBRION | 2 | 共轭梯度算法 |

### 2.5 结果分析

**收敛判断**：
```bash
# 查看 forces
grep "FORCE on" OUTCAR

# 查看能量变化
grep "energy" OUTCAR
```

**优化结果**：
- 计算晶格常数：a ≈ 3.63 Å
- 与实验值误差：< 1%
- 收敛时间：~30 分钟

### 2.6 态密度计算

**INCAR（态密度）**：
```vasp
SYSTEM = Cu_dos
ENCUT = 400
ISMEAR = -5
LORBIT = 11
```

**态密度特征**：
- d 带宽度：~7 eV
- d 带中心：~-3 eV
- s-d 杂化明显
- Fermi 能级附近有态

---

## 三、案例二：Si 半导体能带计算

### 3.1 研究背景

**Si（硅）** 是最重要的半导体材料：
- 金刚石结构
- 间接带隙半导体
- 实验带隙：1.12 eV
- DFT 常用 benchmark 材料

### 3.2 计算流程

```
结构优化 → 自洽计算 → 能带计算 → DOS 计算 → 结果分析
```

### 3.3 Step 1: 结构优化

**POSCAR（Si 金刚石结构）**：
```vasp
Si
1.0
0.0 2.715 2.715
2.715 0.0 2.715
2.715 2.715 0.0
Si
2
Direct
0.0 0.0 0.0
0.25 0.25 0.25
```

**INCAR（优化）**：
```vasp
SYSTEM = Si_relax
ENCUT = 400
IBRION = 2
ISIF = 3
EDIFFG = -0.01
ISMEAR = 0
SIGMA = 0.05
```

### 3.4 Step 2: 自洽计算

**INCAR（SCF）**：
```vasp
SYSTEM = Si_scf
ENCUT = 400
ISMEAR = 0
SIGMA = 0.05
EDIFF = 1E-8
ICHARG = 2
LREAL = .FALSE.
```

**注意**：
- ICHARG = 2：从初始电荷密度开始自洽
- EDIFF = 1E-8：高精度收敛标准

### 3.5 Step 3: 能带计算

**INCAR（能带）**：
```vasp
SYSTEM = Si_band
ENCUT = 400
ISMEAR = 0
SIGMA = 0.05
EDIFF = 1E-8
ICHARG = 11
LORBIT = 11
```

**ICHARG = 11 的含义**：
- 读取自洽电荷密度
- 非自洽计算
- 用于能带、介电函数等

**KPOINTS（高对称性路径）**：
```vasp
K-Path
30
reci
0.0  0.0  0.0  ! Γ
0.5  0.0  0.5  ! X
0.5  0.5  0.5  ! L
0.5  0.25 0.75 ! W
0.5  0.0  0.5  ! X
0.0  0.0  0.0  ! Γ
```

### 3.6 Step 4: DOS 计算

**INCAR（DOS）**：
```vasp
SYSTEM = Si_dos
ENCUT = 400
ISMEAR = 0
SIGMA = 0.05
EDIFF = 1E-8
ICHARG = 11
LORBIT = 11
NEDOS = 2001
```

### 3.7 结果分析

**能带图分析**：
```bash
# 使用 VASPKIT
vaspkit -> 21 -> 211

# 或使用 p4v
p4v &
```

**Si 能带特征**：
- 价带顶（VBM）：Γ 点
- 导带底（CBM）：Γ 点附近
- Si 是间接带隙半导体
- PBE 带隙：~0.7 eV（低估）

**态密度分析**：
- 价带：主要是 Si 3p 轨道
- 导带：主要是 Si 3s, 3p 反键轨道
- 带隙：~0.7 eV

### 3.8 精度对比

| 方法 | 带隙 (eV) | 误差 |
|------|----------|------|
| 实验 | 1.12 | - |
| PBE | 0.70 | -37% |
| PBEsol | 0.65 | -42% |
| HSE06 | 1.12 | 0% |
| GW | 1.30 | +16% |

**HSE06 计算设置**：
```vasp
SYSTEM = Si_hse06
ENCUT = 400
ISMEAR = 0
SIGMA = 0.05
EDIFF = 1E-7
LHFCALC = .TRUE.
HFSCREEN = 0.2
AEXX = 0.25
```

---

## 四、案例三：TiO2 表面计算

### 4.1 研究背景

**TiO2（二氧化钛）** 是重要的光催化材料：
- 金红石结构
- (110) 面是最低能量表面
- 广泛用于光催化、太阳能电池
- 表面结构对性质影响大

### 4.2 计算流程

```
体相优化 → 表面模型构建 → 表面优化 → 表面能计算 → 电子性质
```

### 4.3 Step 1: 体相优化

**POSCAR（TiO2 金红石）**：
```vasp
TiO2
4.59 0.0 0.0
0.0 4.59 0.0
0.0 0.0 2.95
Ti O
2 4
Direct
0.0 0.0 0.0
0.5 0.5 0.5
0.3 0.3 0.0
0.7 0.7 0.0
0.2 0.8 0.5
0.8 0.2 0.5
```

**INCAR（体相优化）**：
```vasp
SYSTEM = TiO2_bulk
ENCUT = 500
IBRION = 2
ISIF = 3
EDIFFG = -0.01
ISMEAR = 0
SIGMA = 0.05
```

### 4.4 Step 2: 表面模型构建

**使用 VASPKIT**：
```bash
# 创建 (110) 表面
vaspkit -> 102 -> 111

# 选择表面和层数
# 表面：110
# 层数：5
# 真空：15
```

**表面模型**：
- 厚度：5 层 TiO2
- 真空层：15 Å
- 底部原子固定
- 表面面积：~21 Å²

### 4.5 Step 3: 表面优化

**INCAR（表面优化）**：
```vasp
SYSTEM = TiO2_110_surface
ENCUT = 500
IBRION = 2
ISIF = 3
EDIFFG = -0.02
ISMEAR = 0
SIGMA = 0.05
LDIPOL = .TRUE.
IDIPOL = 3
```

**关键参数**：
- LDIPOL = .TRUE.：考虑偶极校正
- IDIPOL = 3：z 方向偶极校正
- EDIFFG = -0.02：相对宽松（表面弛豫较小）

### 4.6 Step 4: 表面能计算

**表面能公式**：
```
E_surface = (E_slab - N × E_bulk) / (2 × A)
```

**其中**：
- E_slab：slab 总能量
- N：原子数
- E_bulk：体相每个原子能量
- A：表面面积
- 因子 2：两个表面

**计算步骤**：
```python
# 1. 计算体相每个原子能量
E_bulk = E_bulk_total / atoms_per_cell

# 2. 计算表面能
E_surface = (E_slab - N * E_bulk) / (2 * A)
```

**结果**：
- TiO2 (110) 表面能：~0.5 J/m²
- 实验值：~0.45 J/m²
- 误差：< 10%

### 4.7 Step 5: 电子性质

**态密度分析**：
```vasp
# 在表面优化 INCAR 后添加
ICHARG = 11
LORBIT = 11
```

**表面态特征**：
- Ti 3d 轨道在表面处
- 可能在带隙中出现表面态
- 影响光催化活性

**逸出功计算**：
```bash
vaspkit -> 21 -> 226
```

---

## 五、案例四：Bi2Te3 热电材料分析

### 5.1 研究背景

**Bi2Te3** 是经典热电材料：
- 热电优值 ZT ≈ 1（块体）
- 用于温差发电和制冷
- 研究热点：提高 ZT

**热电三要素**：
- Seebeck 系数（S）
- 电导率（σ）
- 热导率（κ）

### 5.2 热电优值 ZT

**定义**：
```
ZT = (S²σT) / κ = (PF × T) / κ
```

**其中**：
- S：Seebeck 系数 (μV/K)
- σ：电导率 (S/m)
- T：温度 (K)
- κ：热导率 (W/m·K)
- PF = S²σ：功率因子

### 5.3 计算流程

```
结构优化 → 电子结构 → BoltzTraP → 声子计算 → ZT 评估
```

### 5.4 Step 1: 结构优化

**POSCAR（Bi2Te3）**：
```vasp
Bi2Te3
1.0
4.38 0.0 0.0
0.0 4.38 0.0
0.0 0.0 30.4
Bi Te
2 3
Direct
0.0 0.0 0.0
0.5 0.5 0.5
0.0 0.0 0.2
0.0 0.5 0.3
0.5 0.0 0.4
0.5 0.5 0.6
0.0 0.0 0.8
```

**INCAR（优化）**：
```vasp
SYSTEM = Bi2Te3_relax
ENCUT = 400
IBRION = 2
ISIF = 3
EDIFFG = -0.01
ISMEAR = 0
SIGMA = 0.05
```

### 5.5 Step 2: 电子结构

**INCAR（自洽）**：
```vasp
SYSTEM = Bi2Te3_scf
ENCUT = 400
ISMEAR = -5
EDIFF = 1E-8
```

**INCAR（能带）**：
```vasp
SYSTEM = Bi2Te3_band
ENCUT = 400
ISMEAR = -5
EDIFF = 1E-8
ICHARG = 11
LORBIT = 11
```

### 5.6 Step 3: BoltzTraP2 输运计算

**准备文件**：
1. 保证vaspkit输运支持（编译时开启）
2. 准备fort.1（结构文件）

**运行 BoltzTraP2**：
```bash
# 生成输运数据
vaspkit -> 23

# 或使用 boltztrap2
btp2 -f 2 2 6
```

**输出文件**：
- trace.gmu：能量依赖的输运系数
- results.pt：积分后的输运性质

### 5.7 Step 4: 输运性质分析

**Seebeck 系数**：
```python
import numpy as np

# 从 results.pt 读取
data = np.loadtxt('results.pt')

T = data[:, 0]      # 温度
S = data[:, 1]      # Seebeck 系数 (μV/K)
sigma = data[:, 2]  # 电导率 (S/m)
kappa = data[:, 3]  # 电子热导率 (W/mK)
PF = S**2 * sigma  # 功率因子
```

**Bi2Te3 典型值（300K）**：
- S ≈ 220 μV/K
- σ ≈ 1000 S/cm
- PF ≈ 50 μW/cmK²

### 5.8 Step 5: 热导率

**电子热导率**：
```python
# Wiedemann-Franz 关系
L = 2.44e-8  # 洛伦兹数
kappa_e = L * sigma * T
```

**晶格热导率**：
- 需要声子计算（见第十三、十四课）
- Bi2Te3 的 κ_L ≈ 1.8 W/m·K

### 5.9 Step 6: ZT 计算

**计算 ZT**：
```python
# 总热导率
kappa_total = kappa_e + kappa_L

# 热电优值
ZT = (PF * 1e-6 * T) / (kappa_total)  # 假设单位已转换
```

**Bi2Te3 性能**：
| 温度 | PF (μW/cmK²) | κ (W/mK) | ZT |
|------|-------------|----------|-----|
| 300K | 50 | 3.3 | ~1.0 |
| 500K | 45 | 2.5 | ~1.3 |

---

## 六、综合对比

### 6.1 四个案例对比

| 案例 | 材料 | 结构 | 计算类型 | 关键参数 |
|------|------|------|---------|---------|
| 一 | Cu | FCC | 金属优化 | ISMEAR=1 |
| 二 | Si | 金刚石 | 半导体能带 | ICHARG=11 |
| 三 | TiO2 | 金红石 | 表面计算 | LDIPOL |
| 四 | Bi2Te3 | 六方 | 热电分析 | BoltzTraP |

### 6.2 共同要点

**1. 结构优化是基础**
- 任何计算前先优化结构
- 验证结构合理性
- 记录优化参数

**2. 参数设置要合理**
- 金属：ISMEAR=1 或 2
- 半导体：ISMEAR=0 或 -5
- 表面：偶极校正

**3. 收敛性必须检查**
- 能量收敛
- 力收敛
- k 点收敛

**4. 结果需要验证**
- 与实验对比
- 与文献对比
- 误差分析

---

## 七、DFT 计算规范

### 7.1 计算前准备

**1. 明确研究目标**
- 确定研究问题
- 选择计算方法
- 规划计算流程

**2. 选择泛函**
| 类型 | 适用 | 精度 | 速度 |
|------|------|------|------|
| PBE | 通用 | 中 | 快 |
| PBEsol | 固体 | 中+ | 快 |
| HSE06 | 带隙 | 高 | 慢 |
| SCAN | 强关联 | 高 | 中 |

**3. 确定参数**
- ENCUT：通常是 POTCAR 中最大值 1.3-1.5 倍
- k 点： Monkhorst-Pack，足够密
- 收敛标准：EDIFF, EDIFFG

### 7.2 计算中监控

**监控内容**：
```bash
# 能量变化
grep "energy" OUTCAR

# 力收敛
grep "FORCE" OUTCAR

# 离子步
grep "internal" OUTCAR
```

**常见问题**：
- SCF 不收敛：减小 SIGMA，增加 mixing
- 结构优化震荡：减小 EDIFFG
- 内存不足：减小 ENCUT，增大 NGZ

### 7.3 计算后验证

**1. 物理量检查**
- 结构合理性
- 能量范围
- 物理趋势

**2. 收敛性检查**
- 能量收敛
- 参数收敛（k 点、ENCUT）

**3. 结果对比**
- 实验值
- 文献值
- 其他计算

---

## 八、总结

### 8.1 本课要点

1. **四个实战案例**：Cu、Si、TiO2、Bi2Te3
2. **完整计算流程**：从输入到结果分析
3. **关键参数设置**：针对不同材料
4. **综合分析方法**：结合多种计算

### 8.2 下一步学习

**VASP 进阶**：
- GW 计算（多体效应）
- BSE 计算（激子）
- 磁性系统
- NEB 方法（扩散能垒）

**其他软件**：
- Quantum ESPRESSO
- SIESTA
- CP2K

---

**文档版本**: v1.0
**创建日期**: 2026-05-06
**状态**: ✅ 完成
