# VASP INCAR 参数速查表

**版本**: v1.0
**更新日期**: 2026-05-07

---

## 1. 基础参数

### 系统设置

| 参数 | 值 | 说明 |
|------|-----|------|
| `SYSTEM` | 字符串 | 计算任务描述（不影响结果） |
| `ENCUT` | 数值 (eV) | 平面波截断能，通常为赝势最大 ENMAX 的 1.0-1.3 倍 |
| `PREC` | Normal/Accurate/High | 计算精度，影响 ENCUT 和 K 点 |

### 电子结构计算

| 参数 | 值 | 说明 |
|------|-----|------|
| `EDIFF` | 1E-4 ~ 1E-6 | 电子自洽收敛标准 |
| `EDIFFG` | -0.02 ~ -0.05 | 离子步收敛标准（负值=力阈值） |
| `NELM` | 100-200 | 最大 SCF 迭代次数 |
| `NELMIN` | 2-10 | 最小 SCF 迭代次数 |

---

## 2. 泛函与交换关联

### 泛函选择

| 参数 | 值 | 说明 |
|------|-----|------|
| `GGA` | PE/PW91/PBE | GGA 泛函类型 |
| `GGA_COMPAT` | .TRUE./.FALSE. | GGA 兼容性设置（默认 T） |
| `LDAUTYPE` | 1/2/4 | LDA+U 类型 |
| `LDAUL` | n l | 每个元素的 U 值（-1=无） |
| `LDAUU` | 数值 | U 值 (eV) |
| `LDAUJ` | 数值 | J 值 (eV) |
| `LHFCALC` | .TRUE./.FALSE. | Hartree-Fock 计算 |
| `AEXX` | 0-1 | HF 交换比例 |
| `HSE06` | 1 | 使用 HSE06 杂化泛函 |

### 常用泛函组合

```bash
# PBE (最常用)
GGA = PE

# PBEsol (适合固体)
GGA = PS

# SCAN (适合强关联)
GGA = SCAN

# HSE06 (精确带隙)
LHFCALC = .TRUE.
AEXX = 0.25
HFSCREEN = 0.2
```

---

## 3. 平面波与能带

### 平面波参数

| 参数 | 值 | 说明 |
|------|-----|------|
| `ENCUT` | 400-600 | 截断能 (eV) |
| `ENAUG` | ENCUT×2~4 | 电荷密度截断能（PAW 方法） |
| `NGX/NGY/NGZ` | 数值 | FFT 网格（通常自动） |
| `NKRED` | 1-4 | 电子结构计算中 K 点减密 |

### 能带计算

| 参数 | 值 | 说明 |
|------|-----|------|
| `ICHARG` | 0/1/2/11 | 电荷密度来源 |
| `NBANDS` | 数值 | 能带数，通常为价带数×1.2 |
| `FERWE` | 数值 | 费米能级权重 |
| `FERDO` | 数值 | 自旋向下费米能级 |
| `EINT` | min max | 能带计算能量范围 |

---

## 4. K 点与布里渊区

### K 点设置

| 参数 | 值 | 说明 |
|------|-----|------|
| `KPAR` | 1-N | K 点并行数 |
| `NKREDX/NKREDY/NKREDZ` | 数值 | 特定方向减密 |

### KPOINTS 文件格式

```
Automatic mesh
0
Gamma
8  8  8          # Monkhorst-Pack
0  0  0          # 位移
```

```
Line-mode (能带)
0
Line-mode
reciprocal
  0.0  0.0  0.0  ! G
  0.5  0.0  0.5  ! X
```

### K 点密度参考

| 体系类型 | 最小 K 点密度 | 推荐值 |
|---------|--------------|--------|
| 金属 | 12×12×12 | 15×15×15 |
| 半导体 | 8×8×8 | 10×10×10 |
| 绝缘体 | 6×6×6 | 8×8×8 |
| 表面/二维 | 8×8×1 | 10×10×1 |

---

## 5. Smearing 与 Methfessel-Paxton

### ISMEAR 参数

| 值 | 方法 | 适用场景 |
|----|------|----------|
| `0` | Gaussian | 半导体/绝缘体 |
| `-5` | Tetrahedron | 半导体（精确） |
| `1` | Methfessel-Paxton 1阶 | 金属（推荐） |
| `2` | Methfessel-Paxton 2阶 | 金属（高精度） |

### SIGMA 参数

| 体系 | SIGMA 值 |
|------|----------|
| 金属 | 0.1-0.2 |
| 半导体 | 0.05 |
| 绝缘体 | 0.05 |

```bash
# 金属
ISMEAR = 1
SIGMA = 0.1

# 半导体
ISMEAR = 0
SIGMA = 0.05
```

---

## 6. 自旋极化

### 基本磁性计算

| 参数 | 值 | 说明 |
|------|-----|------|
| `ISPIN` | 1/2 | 1=非磁性，2=自旋极化 |
| `MAGMOM` | N×m | 每个原子的初始磁矩 (μB) |
| `NUPDOWN` | 数值 | 自旋向上/向下净差值 |

### 示例

```bash
# 铁磁性 Fe
ISPIN = 2
MAGMOM = 4*2.2

# 反铁磁性 FeO
ISPIN = 2
MAGMOM = 4*2.5 4*-2.5

# 非磁性
ISPIN = 1
```

### 磁矩参考值

| 元素 | 磁矩 (μB) |
|------|-----------|
| Fe | 2.2-2.5 |
| Co | 1.7-1.8 |
| Ni | 0.6-0.7 |
| Mn | 3.0-3.5 |
| Cr | 3.0-3.5 |

---

## 7. 结构优化

### 优化算法 (IBRION)

| 值 | 算法 | 适用场景 |
|----|------|----------|
| `-1` | 不优化 | 固定原子 |
| `0` | 分子动力学 | MD 模拟 |
| `1` | 共轭梯度 (CG) | 稳定，步数多 |
| `2` | 准牛顿 | 快速，内存大 |
| `3` | 有限差分 | 需要数值导数 |
| `5` | RMM-DIIS | 最快，适合初步优化 |
| `6` | 阻尼分子动力学 | 快速，适合初优化 |

### 优化内容 (ISIF)

| 值 | 优化内容 | 说明 |
|----|---------|------|
| `0` | 仅计算力 | 不移动原子 |
| `1` | 计算力和应力 | 不优化 |
| `2` | 仅原子位置 | 固定晶胞 |
| `3` | 原子+晶格 | **最常用**，体积可变 |
| `4` | 原子+晶格形状 | 固定体积 |
| `5` | 原子+晶格+压力 | 固定体积 |
| `6` | 原子+晶格+压力 | 体积可变 |
| `7` | 全部 | 体积和形状均可变 |

### 收敛参数

| 参数 | 值 | 说明 |
|------|-----|------|
| `NSW` | 50-200 | 最大离子步数 |
| `IBRION` | 2 | 优化算法 |
| `ISIF` | 3 | 优化内容 |
| `EDIFFG` | -0.02~-0.05 | 力收敛阈值 |
| `POTIM` | 0.1-1.5 | 步长因子 |
| `SMASS` | -1~3 | NVT 温度控制 |

```bash
# 标准结构优化
IBRION = 2
ISIF = 3
NSW = 100
EDIFFG = -0.02

# 初步优化（更快）
IBRION = 5
EDIFFG = -0.05

# 精细优化
IBRION = 1
EDIFFG = -0.01
```

---

## 8. 自旋轨道耦合

### 参数设置

| 参数 | 值 | 说明 |
|------|-----|------|
| `LSORBIT` | .TRUE./.FALSE. | 开启 SOC |
| `SAXIS` | x y z | 自旋量化轴 |
| `LSPIRAL` | x y z | 螺旋排列 |
| `SOELF` | .TRUE./.FALSE. | 自旋轨道电子 |

```bash
# 开启自旋轨道耦合
LSORBIT = .TRUE.
SAXIS = 0 0 1
```

---

## 9. 光学性质

### 基本设置

| 参数 | 值 | 说明 |
|------|-----|------|
| `LOPTICS` | .TRUE./.FALSE. | 计算介电函数 |
| `CSHIFT` | 0.1-0.5 | 复介电函数移动 |
| `DOSTEIER` | .TRUE./.FALSE. | 使用 Tetrahedron 方法 |
| `LMAXLO` | 数值 | 最大轨道量子数 |

### 计算光学性质流程

```bash
# 第一步：自洽计算
EDIFF = 1E-6
ISMEAR = 0
SIGMA = 0.05

# 第二步：非自洽计算（光学）
ICHARG = 11
LOPTICS = .TRUE.
CSHIFT = 0.1
NBANDS = 实际值×1.5
```

---

## 10. 输出控制

### OUTCAR 内容

| 参数 | 值 | 说明 |
|------|-----|------|
| `NWRITE` | 0-3 | 输出详细程度 |
| `LWAVE` | .TRUE./.FALSE. | 输出 WAVECAR |
| `LCHARG` | .TRUE./.FALSE. | 输出 CHGCAR |
| `LVTOT` | .TRUE./.FALSE. | 输出 LOCPOT |
| `LELF` | .TRUE./.FALSE. | 输出电子局域函数 |
| `LAECHGCAR` | .TRUE./.FALSE. | 输出 ELF |

### 能量输出

| 参数 | 值 | 说明 |
|------|-----|------|
| `ROPT` | 数值 | 赝势优化参数 |
| `EFRAME` | 数值 | 能量输出频率 |
| `I_CONSTRAINED_M` | 0/1/2 | 约束磁矩 |

---

## 11. 并行计算

### MPI 并行

| 参数 | 值 | 说明 |
|------|-----|------|
| `NPAR` | 数值 | 轨道并行数 |
| `KPAR` | 数值 | K 点并行数 |
| `NCORE` | 数值 | 电子并行数 |

### OpenMP

| 参数 | 值 | 说明 |
|------|-----|------|
| `OMP_NUM_THREADS` | 数值 | OpenMP 线程数 |

```bash
# 推荐设置（8 核）
export OMP_NUM_THREADS=1
mpirun -np 8 vasp_std

# 大体系优化
NCORE = 8
KPAR = 4
```

---

## 12. 常见计算模板

### SCF 自洽计算

```bash
SYSTEM = Si SCF
ENCUT = 450
EDIFF = 1E-6
ISMEAR = 0
SIGMA = 0.05
IBRION = -1
NSW = 0
```

### 结构优化

```bash
SYSTEM = Si structure optimization
ENCUT = 450
EDIFF = 1E-6
EDIFFG = -0.02
ISMEAR = 0
SIGMA = 0.05
IBRION = 2
ISIF = 3
NSW = 100
```

### 能带计算

```bash
SYSTEM = Si band structure
ENCUT = 450
EDIFF = 1E-6
ISMEAR = 0
SIGMA = 0.05
ICHARG = 11
IBRION = -1
NSW = 0
```

### 态密度计算

```bash
SYSTEM = Si DOS
ENCUT = 450
EDIFF = 1E-6
ISMEAR = -5
SIGMA = 0.05
ICHARG = 11
LORBIT = 11
```

### 磁性计算

```bash
SYSTEM = Fe magnetic
ENCUT = 500
EDIFF = 1E-6
ISPIN = 2
MAGMOM = 4*2.5
ISMEAR = 1
SIGMA = 0.1
IBRION = 2
ISIF = 3
NSW = 100
```

---

## 13. 参数优先级

```
高精度 > 常规 > 初步筛选

PREC = Accurate  →  ENCUT 自动提高
ISMEAR = -5     →  精度最高（慢）
EDIFF = 1E-7   →  非常严格
EDIFFG = -0.001 →  力收敛极严
```

---

## 14. 常见问题

| 问题 | 解决方案 |
|------|----------|
| SCF 不收敛 | 减小 SIGMA，增加 NELM |
| 优化爆炸 | 减小 POTIM (0.1)，检查 POSCAR |
| 能量为负 | 检查参考态，使用正确的赝势 |
| 带隙为零 | 使用 HSE06 或 GW |

---

**提示**: 使用 `grep -i "param" OUTCAR` 可查看 VASP 使用的实际参数值。
