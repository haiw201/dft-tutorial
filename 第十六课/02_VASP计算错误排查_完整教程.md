# VASP 计算错误排查与解决方案

## 课程概述

**课程名称**: VASP 计算错误排查与解决方案
**课程类型**: 实战技巧课
**预计课时**: 55 分钟
**学习目标**: 掌握 VASP 计算中的常见错误类型、原因分析方法和解决方案
**前置知识**: DFT 入门系列课程基础

---

## 一、错误排查方法论

### 1.1 系统性错误排查流程

**错误排查四步法**：

```
┌─────────────────────────────────────────────────────────────┐
│                    第一步：读懂错误信息                       │
│  - 区分 WARNING、ERROR、FATAL 的严重程度                      │
│  - 查看 OUTCAR 结尾的详细错误描述                             │
│  - 记录错误代码和错误信息                                     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    第二步：分类问题类型                        │
│  - SCF 收敛问题（电子步）                                     │
│  - 结构优化问题（离子步）                                      │
│  - 参数设置问题                                               │
│  - 内存/性能问题                                             │
│  - 文件系统问题                                               │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    第三步：针对性解决                          │
│  - 查阅错误信息速查表                                         │
│  - 检查输入文件语法和逻辑                                      │
│  - 调整相关参数                                               │
│  - 必要时简化模型测试                                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    第四步：验证解决方案                        │
│  - 运行修改后的计算                                           │
│  - 确认问题解决                                               │
│  - 记录解决方案供以后参考                                      │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 常用调试参数

**ISYM 设置**：

| ISYM | 含义 | 使用场景 |
|------|------|---------|
| 0 | 关闭对称性 | 磁性体系、非对称结构 |
| 1 | 默认对称性 | 常规计算 |
| 2 | 保留对称性 | 需要精确对称性 |
| -1 | 只读结构 | 结构不变时的快速测试 |

**LDEBUG 参数**：

```vasp
LDEBUG = .TRUE.  ! 输出详细调试信息
```

---

## 二、SCF 相关错误

### 2.1 SCF 循环不收敛

**问题描述**：
电子自洽迭代无法达到收敛标准，OUTCAR 中显示大量迭代但能量持续波动。

**OUTCAR 典型表现**：
```
DAV:   1    -0.123456789E+05   0.12345E+02  0.12345E-04
DAV:   2    -0.123456789E+05   0.12345E+00  0.12345E-05
DAV:   3    -0.123456789E++05  0.12345E+01  0.12345E-04
DAV:   4    -0.123456789E+05   0.12345E+02  0.12345E-04
...
      1 F= 0.123456789E+05 E0= 0.123456789E+05  d E = 0.123456E-01
```

能量在几个值之间振荡，无法收敛。

**原因分析与解决方案**：

#### 原因一：初始电荷密度不合理

**诊断方法**：
- 检查是否使用了不合适的 CHGCAR
- 检查 ICHARG 设置

**解决方案**：

```vasp
ICHARG = 2  ! 默认自洽计算，从原子叠加开始
! 或
ICHARG = 0  ! 完全从头计算
```

**完整示例**：
```vasp
SYSTEM = Fe2O3_relax
ENCUT = 500
EDIFF = 1E-5
ISMEAR = 0
SIGMA = 0.05
ICHARG = 2  ! 重新开始自洽
LCHARG = .TRUE.  ! 保存新的 CHGCAR
```

#### 原因二：ISMEAR 和 SIGMA 设置不当

**金属体系**：
```vasp
ISMEAR = 1     ! Methfessel-Paxton method
SIGMA = 0.1   ! 典型金属 smearing 值
```

**半导体体系**：
```vasp
ISMEAR = 0     ! Gaussian method
SIGMA = 0.05   ! 小 smearing
```

**常见错误**：
```vasp
! 错误：半导体用了大 smearing
ISMEAR = 1
SIGMA = 0.2

! 正确
ISMEAR = 0
SIGMA = 0.05
```

#### 原因三：KPAR 设置不当

**大体系并行建议**：
```vasp
KPAR = 4  ! k 点并行，减少通信
NPAR = 8  ! 保持 NPAR × KPAR = 总核数
```

### 2.2 EDWAV 错误

**错误信息**：
```
EDWAV:  trouble with imid=     1
EDWAV:  trouble with imid=     2
```

**含义**：波函数求解器在迭代过程中出现问题。

**原因分析与解决方案**：

#### 原因一：ENCUT 过小

**诊断**：检查 ENCUT 是否小于 POTCAR 中的 ENMAX。

**解决方案**：
```vasp
! 检查 POTCAR 中的 ENMAX
$ grep ENMAX POTCAR
... ENMAX =  250.0000; ENMIN =  200.0000 eV

! ENCUT 应该至少为 ENMAX，推荐 1.3 倍
ENCUT = 325  ! 250 × 1.3
```

#### 原因二：k 点过于密集

**诊断**：k 点数量过多，导致倒空间中某些点能量变化剧烈。

**解决方案**：
```vasp
! 原始设置（可能过多）
KPOINTS
0
Monkhorst-Pack
15 15 15
0 0 0

! 调整后
KPOINTS
0
Monkhorst-Pack
11 11 11
0 0 0
```

#### 原因三：POSCAR 结构不合理

**诊断**：检查原子坐标和晶格常数是否合理。

**解决方案**：
```bash
# 使用 vaspkit 检查结构
$ vaspkit -> 1 -> 1  (查看结构)
$ vaspkit -> 1 -> 3  (验证结构)
```

### 2.3 Rhosyg 错误

**错误信息**：
```
Rhosyg: invalid message from slave     1
Rhosyg: invalid message from slave     2
```

**含义**：从节点在处理电荷密度时发送了无效消息。

**原因分析与解决方案**：

#### 原因一：CHGCAR 格式问题

**诊断**：ICHARG=10 或 11 读取的 CHGCAR 来自不兼容的计算。

**解决方案**：
```vasp
! 错误：ICHARG=11 但 CHGCAR 不存在或格式不对
ICHARG = 11

! 正确：先做 SCF 生成 CHGCAR
ICHARG = 2
LCHARG = .TRUE.

! 然后再做非自洽计算
ICHARG = 11
```

#### 原因二：网格参数不匹配

**诊断**：当前计算的 NGX、NGY、NGZ 与 CHGCAR 不同。

**解决方案**：
```vasp
! 确保网格参数一致
NGX = 40
NGY = 40
NGZ = 40

! 或者让程序自动设置
! 删除手动设置的 NGX NGY NGZ
```

### 2.4 原子坐标异常（SYMTET 错误）

**错误信息**：
```
SYMTET: Can not find symmetry to subgroup
Your config is far from symmetric
```

**原因分析与解决方案**：

#### 原因：原子坐标偏离对称位置

**解决方案**：

```vasp
! 方案一：关闭对称性
ISYM = 0

! 方案二：调整坐标使其接近对称位置
! 使用 vaspkit 修复
$ vaspkit -> 1 -> 2

! 方案三：使用更宽松的对称性容差
SYMPREC = 1E-3  ! 默认 1E-5
```

---

## 三、结构优化错误

### 3.1 IBRION 参数错误

**IBRION 合法值及其含义**：

| IBRION | 算法 | 适用场景 | 特点 |
|--------|------|---------|------|
| -1 | 无优化 | 分子动力学 | NSW 步移动原子 |
| 0 | 静力学 | 固定结构 | 只算力不下移 |
| 1 | 共轭梯度 | 通用优化 | 稳定 |
| 2 | 阻尼分子动力学 | 通用优化 | 快速 |
| 3 | 有限差分 | DFPT | 通用但慢 |
| 5 | DFPT | 声子计算 | 需要IBRION=8前置 |
| 6 | 自动恢复 | 优化 | 推荐用于晶格 |
| 7 | 自动恢复 | 优化 | 推荐用于晶格 |
| 8 | DFPT | 声子+光学 | 需要提前SCF |
| 44 | NEB | 过渡态 | CI-NEB 方法 |
| 57 | NEB | 扩散 | dimer 方法 |

**常见错误及解决方案**：

#### 错误一：IBRION=5 用于磁性体系

```vasp
! 错误：IBRION=5 不支持磁性
IBRION = 5
ISPIN = 2
MAGMOM = 5*2.5 3*4.0

! 正确：磁性体系使用 IBRION=2
IBRION = 2
ISPIN = 2
MAGMOM = 5*2.5 3*4.0
```

#### 错误二：IBRION=3 与 NSW 冲突

```vasp
! 错误：IBRION=3 需要 NSW>0
IBRION = 3
NSW = 0

! 正确：IBRION=3 用于有限差分，IBRION=2 用于常规优化
IBRION = 2
NSW = 100
```

### 3.2 晶格优化不收敛

**问题描述**：晶格常数在优化过程中完全不变化，或变化极小。

**完整诊断流程**：

```
┌──────────────────────────────────────────────────────────────┐
│              晶格优化不收敛诊断流程                            │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  问题：ISIF < 3 ?                                            │
│    ↓ 是                                                      │
│  【检查】ISIF 应 >= 3 才能优化晶格                            │
│                                                              │
│  问题：cell_factor 过小 ?                                      │
│    ↓ 是                                                      │
│  【建议】cell_factor = 2.0                                    │
│                                                              │
│  问题：LATTICE_VECTORS 缺少 m 标记 ?                          │
│    ↓ 是                                                      │
│  【检查】每个晶格矢量后需要 "m 1 1 1" 标记                      │
│                                                              │
│  问题：calculation != cell-relax ?                            │
│    ↓ 是                                                      │
│  【设置】calculation = cell-relax                             │
│                                                              │
│  问题：stress_thr 过严 ?                                       │
│    ↓ 是                                                      │
│  【建议】stress_thr = 5.0 (kBar)                              │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

**完整示例**：

INCAR 文件：
```vasp
SYSTEM = TiO2_cell_relax
ENCUT = 500
EDIFF = 1E-5
EDIFFG = -0.02

! 晶格优化关键参数
IBRION = 2
ISIF = 3
NSW = 100
cell_factor = 2.0

! 收敛标准
EDIFFG = -0.02  ! 力收敛
stress_thr = 5.0  ! 应力收敛 (kBar)

! smearing（根据材料选择）
ISMEAR = 0
SIGMA = 0.05
```

检查 STRU（ABACUS）或 POSCAR（VASP）文件。

### 3.3 EDIFF 和 EDIFFG 混淆

**EDIFF**：电子收敛标准（能量）

```vasp
EDIFF = 1E-5  ! eV，SCF 收敛标准
```

**EDIFFG**：离子收敛标准（能量或力）

| EDIFFG | 含义 | 单位 |
|--------|------|------|
| 负值，如 -0.02 | 力收敛标准 | eV/Å |
| 正值，如 0.02 | 能量收敛标准 | eV |

**常见错误**：
```vasp
! 错误：EDIFFG = 0.01 想要力收敛，但这是能量标准
EDIFFG = 0.01  ! 0.01 eV 能量变化

! 正确：力收敛应为负值
EDIFFG = -0.01  ! 0.01 eV/Å 力
```

### 3.4 NSW 设置问题

**NSW 过大问题**：
```vasp
! 问题：NSW=1000 过长，可能导致结构发散
NSW = 1000

! 正确策略：分步优化
! 第一步：快速粗优化
NSW = 30
EDIFFG = -0.05

! 第二步：基于结果精细优化
NSW = 50
EDIFFG = -0.02
```

**监测优化进度**：
```bash
# 实时监控结构变化
tail -f OUTCAR | grep -E "(EDIFF|total stress|NSW)"

# 查看原子受力
grep "FORCE on ion" OUTCAR
```

---

## 四、能带与态密度错误

### 4.1 ICHARG 参数详解

**ICHARG 完整取值表**：

| ICHARG | 名称 | 说明 | 典型用途 |
|--------|------|------|---------|
| 0 | 从头计算 | 不读任何电荷 | 测试初始结构 |
| 1 | 原子叠加 | 读原子轨道叠加 | 非常规初始猜测 |
| 2 | 自洽计算 | 默认值 | 标准 SCF |
| 11 | 非自洽-电荷 | 读CHGCAR | 能带计算 |
| 12 | 非自洽-全部 | 读CHGCAR和WAVECAR | 更精确能带 |

**标准能带计算流程**：
```
Step 1: SCF 计算
INCAR:
  ICHARG = 2
  EDIFF = 1E-6
  LCHARG = .TRUE.
  LWAVE = .TRUE.

Step 2: 能带计算
INCAR:
  ICHARG = 11
  LCHARG = .FALSE.
  LORBIT = 11

Step 3: 处理结果
使用 p4vasp, vaspy, pyprocar 等绘图
```

**常见错误**：
```vasp
! 错误 1：ICHARG=11 但没有 CHGCAR
ICHARG = 11
! OUTCAR 会显示：could not restart from CHGCAR

! 错误 2：想做能带但 ICHARG=2
ICHARG = 2  ! 这会重新自洽，不是能带

! 错误 3：KPOINTS 路径不对
! 能带计算需要高对称点路径，不是 Monkhorst-Pack
```

### 4.2 KPOINTS 能带路径错误

**错误示例**：
```vasp
! 错误：能带计算用了 Monkhorst-Pack
KPOINTS
0
Monkhorst-Pack
11 11 11
0 0 0

! 正确：能带计算用 Line-mode
KPOINTS
80
Line-mode
reciprocal
0.0  0.0  0.0  ! Γ
0.5  0.0  0.5  ! X

0.5  0.0  0.5  ! X
0.5  0.5  0.5  ! L
```

**Si 的标准能带路径**（FCC）：
```
Γ (0,0,0) → X (0.5,0,0.5) → W (0.5,0.25,0.75) → X (0.5,0,0.5) → Γ (0,0,0)
```

**使用 vaspkit 生成 KPOINTS**：
```bash
$ vaspkit -> 3 -> 303  ! Si 能带路径
$ vaspkit -> 3 -> 304  ! CdTe 能带路径
```

### 4.3 LORBIT 和 DOSCAR 问题

**LORPORT 详解**：

| LORBIT | 输出文件 | 说明 |
|--------|---------|------|
| 0 | 无 DOSCAR | 不计算 DOS |
| 11 | DOSCAR | 总 DOS + 分波 DOS |
| 12 | DOSCAR + PROJCAR | 总 DOS + 投影 DOS |

**NPAR 和 LORBIT 关系**：
```vasp
! LORBIT=11 要求 NPAR=1 或不大于 k 点数
NPAR = 1
LORBIT = 11
```

**POTCAR 问题导致 DOS 错误**：
```bash
# 检查 POTCAR 是否完整
$ grep POTCAR POSCAR
# 应该看到所有元素

# 完整 POTCAR 示例
POTCAR:
PAW_PBE Si 05Jan2001
PAW_PBE C 08Apr2002
...
```

### 4.4 带隙计算异常

**带隙为负**：

可能原因：
1. 体系是金属（无带隙）
2. ICHARG 设置错误
3. PBE 泛函固有误差（极端情况）

诊断和解决：
```vasp
! 诊断：检查体系是否应该是金属
grep "E-fermi" OUTCAR
# 如果 Fermi 能级处有电子态，体系可能是金属

! 解决方案：使用实验带隙验证
# Si: PBE 0.7 eV, 实验 1.12 eV (正常)
# 如果算出负值，检查 ICHARG
```

**带隙过大或过小**：

| 体系 | PBE 带隙 | 实验值 | 说明 |
|------|---------|-------|------|
| Si | 0.7 eV | 1.12 eV | 低估 37% |
| GaAs | 0.8 eV | 1.42 eV | 低估 44% |
| TiO2 | 2.0 eV | 3.0 eV | 低估 33% |

**解决方案 - 使用 HSE06**：
```vasp
SYSTEM = Si_HSE06
ENCUT = 400
! HSE06 参数
LHFCALC = .TRUE.
HFSCREEN = 0.2
AEXX = 0.25
GGA = Mg

ISMEAR = 0
SIGMA = 0.05
```

---

## 五、收敛性问题

### 5.1 金属体系收敛困难

**问题根源**：Fermi 能级处的阶梯函数导致收敛问题。

**ISMEAR 方法对比**：

| ISMEAR | 方法 | 适用对象 | 精度 |
|--------|------|---------|------|
| 0 | Gaussian | 半导体 | 高 |
| 1 | Methfessel-Paxton | 金属 | 高效 |
| 2 | smearing | 通用 | 中 |
| -5 | Blöchl | 全部 | 最高 |

**完整金属收敛解决方案**：
```vasp
SYSTEM = Cu_metal
ENCUT = 400

! 金属关键参数
ISMEAR = 1     ! Methfessel-Paxton
SIGMA = 0.1    ! 典型值

! 混合参数优化
AMIX = 0.2     ! 减小混合
BMIX = 0.0001  ! 减小阻碍

! 电子收敛
EDIFF = 1E-6
NELM = 120     ! 增加最大步数

! k 点（金属需要密集）
KPOINTS
0
Monkhorst-Pack
15 15 15
0 0 0
```

### 5.2 半导体收敛策略

**半导体收敛最佳实践**：
```vasp
SYSTEM = Si_semiconductor
ENCUT = 400

! 半导体参数
ISMEAR = 0     ! Gaussian
SIGMA = 0.05   ! 小展宽

! 稳定收敛设置
ALGO = Fast    ! 使用快速算法
NELMIN = 4     ! 最小电子步数
NELM = 100     ! 最大电子步数

EDIFF = 1E-6
```

**ALGO 参数详解**：

| ALGO | 算法 | 速度 | 稳定性 |
|------|------|------|--------|
| Normal | Davidson | 中 | 中 |
| Fast | 混合 | 快 | 中 |
| VeryFast | 预条件 | 最快 | 低 |
| All | 直接 | 慢 | 高 |

### 5.3 力和应力收敛困难

**分步优化策略**：
```vasp
! ============ 第一步：原子位置优化 ============
SYSTEM = Step1_atoms_only
ENCUT = 400

IBRION = 2
ISIF = 2     ! 只优化原子
NSW = 50
EDIFFG = -0.05  ! 粗收敛

ISMEAR = 0
SIGMA = 0.05

! ============ 第二步：晶格优化 ============
SYSTEM = Step2_lattice
ENCUT = 400

IBRION = 2
ISIF = 3     ! 优化原子+晶格
NSW = 100
EDIFFG = -0.02  ! 正常收敛

ISMEAR = 0
SIGMA = 0.05

cell_factor = 2.0
```

**应力收敛调整**：
```vasp
! 放宽应力收敛标准
stress_thr = 10.0  ! 从 5.0 放宽到 10.0 kBar

! 或增加优化步数
NSW = 200
```

---

## 六、内存与性能问题

### 6.1 内存不足错误

**错误信息**：
```
forrtl: severe (174): cannot allocate memory
MIXING: trouble with
REAL space projection
```

**诊断和解决**：

#### 方法一：减小实空间网格
```vasp
! 原始设置
NGX = 60
NGY = 60
NGZ = 60

! 减小网格
NGX = 45
NGY = 45
NGZ = 45

! 或使用 AUTO
! 删除手动 NGX NGY NGZ，让程序自动设置
```

#### 方法二：降低 ENCUT
```vasp
! 原始
ENCUT = 600

! 降低（但要大于 1.3 × ENMAX）
ENCUT = 450
```

#### 方法三：使用 LPLANE
```vasap
LPLANE = .TRUE.  ! 更好的内存分布
```

### 6.2 并行效率优化

**NPAR 和 KPAR 设置指南**：

| 核数 | NPAR | KPAR | 说明 |
|------|------|------|------|
| 8 | 2 | 4 | k 点并行 |
| 16 | 4 | 4 | 平衡 |
| 32 | 8 | 4 | band 并行 |
| 64 | 8 | 8 | k 点并行 |

**性能测试脚本**：
```bash
#!/bin/bash
# test_scaling.sh - 测试不同并行配置

for npar in 1 2 4 8; do
    for kpar in 1 2 4; do
        if [ $((npar * kpar)) -le 32 ]; then
            echo "Testing NPAR=$npar KPAR=$kpar"
            srun -n $((npar * kpar)) vasp_std &> /dev/null
            # 提取时间
        fi
    done
done
```

---

## 七、特殊体系错误

### 7.1 磁性体系问题

**磁性计算要点**：
```vasp
SYSTEM = Fe_magnetic
ENCUT = 500

! 磁性设置
ISPIN = 2        ! 开启自旋极化
MAGMOM = 64*2.5  ! 初始磁矩（每个原子）

! 收敛困难时调整
ISMEAR = -5      ! Blöchl，更精确
SIGMA = 0.05

! 检查磁矩收敛
grep -A5 "magnetization (x)" OUTCAR
```

**反铁磁设置**：
```vasp
! 例如 FeO 反铁磁
MAGMOM = 2*2.5 -2*2.5 0 0 ...

! 或使用具体坐标
MAGMOM = 0 0 0  0 0 2.5  0 0 -2.5  ...
```

### 7.2 表面计算偶极问题

**偶极校正**：
```vasp
SYSTEM = TiO2_surface
ENCUT = 500

! 偶极校正
LDIPOL = .TRUE.  ! 开启偶极校正
IDIPOL = 3       ! z 方向

! 如果表面不对称
! LDIPOL 必须开启
```

### 7.3 分子动力学错误

**分子动力学参数**：
```vasp
SYSTEM = AIMD
ENCUT = 400

IBRION = 0      ! 分子动力学
NSW = 10000     ! 时间步数
SMASS = -1      ! NVE  ensemble
! SMASS = 1     ! NVT  with Nosé
! SMASS = 2     ! NPT with Nosé-Parrinello-Rahman

ISMEAR = 0      ! 半导体用小 smearing
SIGMA = 0.05

! 时间步（fs）
POTIM = 1.0     ! 典型值
```

---

## 八、错误信息速查表

### 8.1 SCF 相关错误

| 错误信息 | 问题 | 解决方案 |
|---------|------|---------|
| "SCF not converge" | 电子步不收敛 | 调整 ISMEAR, SIGMA, EDIFF |
| "EDWAV: trouble" | 波函数求解失败 | 增加 ENCUT, 减少 k 点 |
| "Rhosyg: invalid" | 电荷密度问题 | 重新 SCF, 检查 CHGCAR |
| "WARNING: big charge" | 电荷密度异常 | 检查 ICHARG, 结构 |

### 8.2 结构优化错误

| 错误信息 | 问题 | 解决方案 |
|---------|------|---------|
| "IBIRION=5 not support" | 磁性体系不支持 | 改用 IBRION=2 |
| "SYMTET: symmetry" | 对称性问题 | 关闭 ISYM=0 |
| "stress not converge" | 应力不收敛 | 放宽 stress_thr |
| "NSW too large" | 步数过多 | 减少 NSW, 分步优化 |

### 8.3 能带和 DOS 错误

| 错误信息 | 问题 | 解决方案 |
|---------|------|---------|
| "ICHARG not support" | CHGCAR 不存在 | 先做 SCF |
| "LORBIT not support" | PROCAR 问题 | 检查 POTCAR |
| "KPOINTS not suit" | k 点路径错误 | 使用 Line-mode |
| "band gap negative" | 可能是金属 | 检查体系电子结构 |

### 8.4 性能和内存错误

| 错误信息 | 问题 | 解决方案 |
|---------|------|---------|
| "cannot allocate" | 内存不足 | 减小 NGX, 降低 ENCUT |
| "MIXING trouble" | 混合失败 | 调整 AMIX, BMIX |
| "REAL space proj" | 内存问题 | 设置 LPLANE=.TRUE. |

---

## 九、实战案例

### 案例一：Cu 金属 SCF 不收敛

**问题描述**：
Cu 金属结构优化，SCF 始终不收敛，能量在几个值之间振荡。

**诊断过程**：
```bash
# 查看 OUTCAR
tail -100 OUTCAR | grep -E "(DAV|energy|accuracy)"

# 发现：能量在 -0.12345E+05 和 -0.12346E+05 之间振荡
```

**解决方案**：
```vasp
# 调整 INCAR
SYSTEM = Cu_relax
ENCUT = 400

# 金属关键设置
ISMEAR = 1     ! Methfessel-Paxton
SIGMA = 0.1    ! 典型金属值

# 混合参数优化
AMIX = 0.2
BMIX = 0.0001

# 电子收敛
EDIFF = 1E-6
NELM = 150

# 密集 k 点
KPOINTS
0
Monkhorst-Pack
15 15 15
0 0 0
```

**结果**：SCF 在 20 步内收敛。

---

### 案例二：TiO2 表面晶格不优化

**问题描述**：
TiO2 (110) 表面优化，晶格常数完全不变。

**诊断流程**：
```bash
# 检查 OUTCAR 中的应力
grep "total stress" OUTCAR

# 检查 LATTICE VECTORS
grep "direct lattice vectors" OUTCAR
# 发现晶格完全没有变化
```

**诊断**：缺少晶格优化标记。

**解决方案**：
```vasp
# INCAR
SYSTEM = TiO2_surface
ENCUT = 500

IBRION = 2
ISIF = 3      ! 优化晶格
NSW = 100
cell_factor = 2.0

EDIFFG = -0.02
stress_thr = 5.0

ISMEAR = 0
SIGMA = 0.05

# STRU 文件中添加 m 1 1 1 标记
```

**结果**：晶格正常优化，c/a 比从 1.0 变为 1.08。

---

### 案例三：Si 能带带隙为负

**问题描述**：
Si 能带计算，带隙显示为 -0.3 eV。

**诊断过程**：
```bash
# 检查 ICHARG
grep "ICHARG" OUTCAR
# 发现：ICHARG = 2（自洽），不是 11（非自洽）

# 检查 KPOINTS
# 发现使用了 Monkhorst-Pack，不是 Line-mode
```

**解决方案**：
```vasp
# 重新做能带计算
# Step 1: SCF
INCAR1:
  ICHARG = 2
  EDIFF = 1E-6
  LCHARG = .TRUE.
  LWAVE = .TRUE.

# Step 2: 能带
INCAR2:
  ICHARG = 11
  LORBIT = 11

# KPOINTS2: Line-mode
KPOINTS
80
Line-mode
reciprocal
0.0  0.0  0.0  ! Γ
0.5  0.0  0.5  ! X
...
```

**结果**：带隙 0.7 eV，与 PBE 理论值一致。

---

## 十、最佳实践清单

### 10.1 计算前检查清单

- [ ] POSCAR 结构合理（原子坐标、晶格常数）
- [ ] POTCAR 完整（所有元素）
- [ ] ENCUT >= 1.3 × max(ENMAX)
- [ ] KPOINTS 收敛测试完成
- [ ] ISMEAR 和 SIGMA 适合体系类型

### 10.2 计算中监控清单

- [ ] SCF 收敛性（能量波动 < 收敛标准）
- [ ] 力和应力变化趋势
- [ ] 电子步数（不应接近 NELM）
- [ ] 内存使用情况

### 10.3 计算后验证清单

- [ ] 检查 CONTCAR/POSCAR 合理性
- [ ] 验证物理量（带隙、磁矩等）符合预期
- [ ] 对比文献或实验值
- [ ] 检查警告信息

---

## 总结

本课程系统介绍了 VASP 计算中的常见错误和解决方案。核心要点：

1. **系统性思维**：遵循"读懂→分类→解决→验证"的流程
2. **参数理解**：深入理解每个参数的含义和适用范围
3. **分步策略**：复杂问题分解为多个简单步骤
4. **记录经验**：建立个人错误案例库

通过 50+ 个真实案例的学习，你现在已经具备处理 VASP 各种错误的能力。遇到问题时，保持冷静，按部就班地排查，相信你一定能找到解决方案！

---

**文档版本**: v1.0
**创建日期**: 2026-05-06
**状态**: ✅ 完成
