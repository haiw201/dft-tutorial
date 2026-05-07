# VASP 错误代码速查表

**版本**: v1.0
**更新日期**: 2026-05-07

---

## 1. OUTCAR 警告信息

### WARNING 类

| 警告信息 | 原因 | 解决方案 |
|---------|------|----------|
| `WARNING: small aliasing (not a problem)` | K 点网格较小 | 通常可忽略 |
| `WARNING: aliasing not completely avoided` | K 点网格不理想 | 可忽略，不影响结果 |
| `WARNING: substract GRIDC` | 电荷密度 FFT 问题 | 检查 ENCUT |
| `WARNING: POA charge density missing` | 需要先跑 CHGCAR | 使用 ICHARG=1 |
| `WARNING: neighbor cells were empty` | K 点过少 | 增加 K 点密度 |

---

## 2. FATAL 错误（计算终止）

### 文件相关错误

| 错误信息 | 原因 | 解决方案 |
|---------|------|----------|
| `POSCAR not found` | 缺少 POSCAR | 检查文件名和路径 |
| `POSCAR: invalid` | POSCAR 格式错误 | 检查文件格式 |
| `POSCAR too large` | 超胞原子数过多 | 减小超胞或用别的办法 |
| `POTCAR not found` | 缺少 POTCAR | 合并正确的赝势 |
| `POTCAR: the following文件中找不到原子类型` | POTCAR 元素不匹配 | 检查元素顺序 |
| `KPOINTS not found` | 缺少 KPOINTS | 检查文件名 |
| `INCAR not found` | 缺少 INCAR | 创建 INCAR 文件 |

### 赝势相关错误

| 错误信息 | 原因 | 解决方案 |
|---------|------|----------|
| `ERROR: the pseudopotential has too few wavefunctions` | 赝势版本不兼容 | 更新赝势或 VASP |
| `POTCAR: data do not match` | 轨道文件与赝势不匹配 | 使用正确的轨道文件 |
| `VASP for the current root id was not compiled with this routine` | 功能未启用 | 检查 VASP 版本 |
| `exact exchange not supported` | VASP 不支持 Hartree-Fock | 使用标准泛函 |

### 内存相关错误

| 错误信息 | 原因 | 解决方案 |
|---------|------|----------|
| `Not enough memory` | 内存不足 | 减少 KPAR/NCORE/NBANDS |
| `malloc: failed to allocate` | 内存分配失败 | 减小计算规模 |
| `forrtl: severe` | 内存问题 | 检查系统资源 |

### 计算参数错误

| 错误信息 | 原因 | 解决方案 |
|---------|------|----------|
| `Too many bands are empty` | NBANDS 设置过小 | 增加 NBANDS |
| `TOO FEW K-POINTS` | K 点数不足 | 增加 K 点 |
| `BRION difficulties` | 结构优化问题 | 检查 POSCAR |
| `ZBRENT: fatal error` | 结构优化算法问题 | 尝试其他 IBRION |
| `ERROR: sub-space matrix could not be orthogonalized` | 电子结构问题 | 增加 NBANDS |
| `EDWAV: internal error, the gradient is not for an energy` | 电子步问题 | 调整 EDIFF |

---

## 3. SCF 不收敛

### 常见原因

| 原因 | 表现 | 解决方案 |
|------|------|----------|
| 初始结构不合理 | 第一步力很大 | 检查 POSCAR |
| ENCUT 太小 | 能量持续波动 | 增加 ENCUT |
| K 点不足 | 能量不收敛 | 增加 K 点密度 |
| 金属体系未设置 ISMEAR | 电荷密度震荡 | 设置 ISMEAR=1 |
| 混合参数不当 | 收敛过慢 | 调整 AMIX/BroydenMix |

### 解决方案

```bash
# 金属体系
ISMEAR = 1
SIGMA = 0.1

# 半导体
ISMEAR = 0
SIGMA = 0.05

# 提高收敛稳定性
NELMDL = -6
AMIX = 0.2
BMIX = 0.001
```

---

## 4. 结构优化问题

### 优化不收敛

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 力不收敛 | 初始结构差 | 预优化结构 |
| 应力不收敛 | 晶格优化问题 | 减小 ISIF |
| 优化爆炸 | 步长太大 | POTIM=0.1 |
| 陷入局部最小 | 初始结构差 | 重新随机化位置 |

### 优化标记问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 晶格不变 | 缺少 cell_factor | 添加 `cell_factor = 2.0` |
| 晶格不变 | 缺少 m 1 1 1 | STRU 文件添加标记 |
| 原子位置不变 | IBRION=-1 | 设置正确的 IBRION |

---

## 5. 能带计算问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 能带不连续 | K 路径问题 | 检查 KPOINTS |
| 带隙为 0 | 半导体被当成金属 | ISMEAR=0 |
| EIGENVAL 无数据 | 计算未完成 | 完成 SCF 计算 |
| PROCAR 无数据 | LORBIT=0 | 设置 LORBIT>=10 |

---

## 6. OUTCAR 关键词解读

### 能量相关

| 关键词 | 含义 |
|--------|------|
| `TOTEN` | 最终总能 (eV) |
| `FREE ENERGIE` | 自由能 |
| `energy  without entropy` | 无熵能量 |
| `enthalpy` | 焓 |

### 收敛相关

| 关键词 | 含义 |
|--------|------|
| `reached required accuracy` | 已达到收敛 |
| `ALPHA` | 自旋极化因子 |
| `Broyden` | Broyden 混合 |

### 结构相关

| 关键词 | 含义 |
|--------|------|
| `TOTAL-FORCE` | 总力 |
| `TOTAL-PRESSURE` | 总压力 (kBar) |
| `FORCES:` | 原子受力 |
| `STRESS` | 应力张量 |

---

## 7. 常用排查命令

```bash
# 查看最后 50 行
tail -50 OUTCAR

# 搜索错误
grep -i "error\|fatal" OUTCAR

# 查看收敛状态
grep "reached required" OUTCAR

# 查看能量
grep "TOTEN" OUTCAR | tail -5

# 查看力
grep "FORCES:" OUTCAR | tail -10

# 查看应力
grep "total pressure" OUTCAR

# 查看计算时间
grep "total cpu time" OUTCAR
```

---

## 8. 错误排查流程

```
1. 查看 OUTCAR 结尾
   ↓
2. 搜索 "ERROR" 或 "FATAL"
   ↓
3. 根据错误信息查表
   ↓
4. 检查 INCAR/POSCAR/KPOINTS/POTCAR
   ↓
5. 修复后重新计算
```

---

## 9. 预防措施

| 措施 | 说明 |
|------|------|
| 先做单体计算 | 测试参数是否正确 |
| 保存中间结果 | 使用 ICHARG=1 读取电荷 |
| 设置合理范围 | EDIFF=1E-5, EDIFFG=-0.02 |
| 检查赝势 | 确认元素和版本匹配 |
| 小体系测试 | 先用小体系验证方法 |

---

**提示**: 大多数错误源于输入文件问题，优先检查 POSCAR、INCAR 和 POTCAR。
