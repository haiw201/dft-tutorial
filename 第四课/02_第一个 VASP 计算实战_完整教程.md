# 第四课：第一个 VASP 计算实战

**课程时长**: 25 分钟视频 + 3500 字图文  
**难度等级**: ⭐⭐⭐⭐⭐ (需要第三课基础)  
**学习目标**: 独立完成第一个 VASP 计算，掌握结果分析技巧

---

## 一、引言

前三节课我们学习了 DFT 的基本原理和输入文件准备。从这节课开始，我们将进入真正的实战阶段！

**你将学会**:
1. ✅ 准备计算环境
2. ✅ 创建和检查输入文件
3. ✅ 提交 VASP 计算
4. ✅ 实时监控计算进度
5. ✅ 分析输出结果
6. ✅ 验证计算正确性

**先修知识**:
- 第一课：DFT 基本概念
- 第二课：赝势、基组、SCF、K 点
- 第三课：VASP 输入文件

---

## 二、计算环境准备

### 2.1 环境选择

**选项 1: 本地计算机**
- **优点**: 方便学习，无需排队
- **缺点**: 计算能力有限
- **适用**: 学习和测试小体系

**选项 2: 超算中心**
- **优点**: 计算能力强，适合大体系
- **缺点**: 需要申请账号，可能需要排队
- **适用**: 实际研究和生产计算

### 2.2 检查 VASP 安装

**本地检查**:
```bash
# 检查 VASP 是否可用
which vasp_std

# 检查版本
vasp_std -v
```

**输出示例**:
```
/usr/local/bin/vasp_std
VASP 5.4.4
```

**超算加载模块**:
```bash
# 查看可用模块
module avail vasp

# 加载 VASP
module load vasp/5.4.4

# 验证
which vasp_std
```

### 2.3 创建工作目录

```bash
# 创建教程目录
mkdir -p ~/vasp_tutorials/lesson4

# 进入工作目录
cd ~/vasp_tutorials/lesson4

# 创建计算目录
mkdir Si_calc
cd Si_calc
```

---

## 三、准备输入文件

### 3.1 创建 POSCAR

使用文本编辑器创建 POSCAR：

```bash
vim POSCAR
```

输入 Si 金刚石结构：

```
Si diamond structure
5.431
  0.0  0.5  0.5
  0.5  0.0  0.5
  0.5  0.5  0.0
Si
8
Direct
  0.00  0.00  0.00
  0.00  0.50  0.50
  0.50  0.00  0.50
  0.50  0.50  0.00
  0.25  0.25  0.25
  0.25  0.75  0.75
  0.75  0.25  0.75
  0.75  0.75  0.25
```

**检查**:
```bash
cat POSCAR
```

### 3.2 创建 INCAR

```bash
vim INCAR
```

输入单点能计算参数：

```vasp
SYSTEM = Si_single_point
ENCUT = 450
ISMEAR = 0
SIGMA = 0.05
IBRION = -1
NSW = 0
EDIFF = 1.0e-6
NELM = 100
LWAVE = .FALSE.
LCHARG = .FALSE.
LREAL = .FALSE.
```

**参数说明**:
- `SYSTEM`: 体系描述
- `ENCUT`: 截断能 450 eV
- `ISMEAR = 0`: Gaussian 展宽（半导体）
- `SIGMA = 0.05`: 展宽宽度
- `IBRION = -1`: 单点能计算
- `NSW = 0`: 不优化结构
- `EDIFF = 1.0e-6`: 电子收敛标准

### 3.3 创建 KPOINTS

```bash
vim KPOINTS
```

输入 K 点设置：

```
Si k-points
0
Monkhorst-Pack
6 6 6
0 0 0
```

### 3.4 组合 POTCAR

```bash
# 设置赝势库路径（根据实际情况修改）
export VASP_PSP_DIR=/path/to/potentials

# 组合 POTCAR
cat $VASP_PSP_DIR/POT_GGA_PAW_PBE/Si/POTCAR > POTCAR

# 检查赝势
grep TITEL POTCAR
```

**输出**:
```
TITEL  = PAW_PBE Si 04Jan2002
```

### 3.5 验证文件

```bash
# 列出所有文件
ls -l POSCAR INCAR KPOINTS POTCAR
```

**确保四个文件都存在**！

---

## 四、文件检查

### 4.1 手动检查

**检查 POSCAR**:
```bash
head -20 POSCAR
```

**检查清单**:
- [ ] 晶格常数正确（5.431 Å）
- [ ] 晶格矢量格式正确
- [ ] 元素符号正确（Si）
- [ ] 原子数正确（8）
- [ ] 坐标类型明确（Direct）
- [ ] 有 8 行原子坐标

**检查 INCAR**:
```bash
cat INCAR
```

**检查清单**:
- [ ] ENCUT = 450
- [ ] ISMEAR = 0
- [ ] IBRION = -1
- [ ] NSW = 0
- [ ] 无拼写错误

**检查 KPOINTS**:
```bash
cat KPOINTS
```

**检查清单**:
- [ ] 第 2 行为 0（自动生成）
- [ ] 方法为 Monkhorst-Pack
- [ ] 网格为 6 6 6

**检查 POTCAR**:
```bash
grep TITEL POTCAR
grep "ZVAL" POTCAR
```

**检查清单**:
- [ ] 元素正确（Si）
- [ ] 赝势类型正确（PAW_PBE）
- [ ] 电子数合理（4.00）

### 4.2 使用检查脚本

创建 `check_files.py`:

```python
#!/usr/bin/env python3
"""
VASP 输入文件检查脚本
"""

import os
import sys

def check_poscar(filename):
    """检查 POSCAR 文件格式"""
    if not os.path.exists(filename):
        print(f"❌ {filename} 不存在")
        return False
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    if len(lines) < 9:
        print(f"❌ {filename} 行数不足")
        return False
    
    print(f"✅ {filename} 存在")
    print(f"   注释：{lines[0].strip()}")
    print(f"   晶格常数：{lines[1].strip()}")
    print(f"   元素：{lines[5].strip()}")
    print(f"   原子数：{lines[6].strip()}")
    
    # 检查原子数
    n_atoms = int(lines[6].strip())
    n_coords = len(lines) - 8
    
    if n_atoms != n_coords:
        print(f"   ❌ 原子数不匹配：声明 {n_atoms}，实际 {n_coords}")
        return False
    
    print(f"   ✅ 原子数匹配")
    return True

def check_incar(filename):
    """检查 INCAR 文件"""
    required_params = ['ENCUT', 'ISMEAR', 'SIGMA', 'IBRION', 'NSW']
    
    if not os.path.exists(filename):
        print(f"❌ {filename} 不存在")
        return False
    
    with open(filename, 'r') as f:
        content = f.read().upper()
    
    print(f"✅ {filename} 存在")
    
    all_ok = True
    for param in required_params:
        if param in content:
            print(f"   ✅ {param} 已设置")
        else:
            print(f"   ⚠️  {param} 未设置")
            all_ok = False
    
    return all_ok

def check_kpoints(filename):
    """检查 KPOINTS 文件"""
    if not os.path.exists(filename):
        print(f"❌ {filename} 不存在")
        return False
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    if len(lines) < 5:
        print(f"❌ {filename} 行数不足")
        return False
    
    print(f"✅ {filename} 存在")
    print(f"   注释：{lines[0].strip()}")
    print(f"   生成方式：{lines[2].strip()}")
    print(f"   网格：{lines[3].strip()}")
    
    return True

def check_potcar(filename):
    """检查 POTCAR 文件"""
    if not os.path.exists(filename):
        print(f"❌ {filename} 不存在")
        return False
    
    print(f"✅ {filename} 存在")
    
    # 检查元素数量
    with open(filename, 'r') as f:
        content = f.read()
    
    n_elements = content.count('TITEL')
    print(f"   元素数量：{n_elements}")
    
    if n_elements == 0:
        print(f"   ❌ 未找到元素信息")
        return False
    
    return True

def main():
    """主函数"""
    print("=" * 50)
    print("VASP 输入文件检查")
    print("=" * 50)
    print()
    
    files = {
        'POSCAR': check_poscar,
        'INCAR': check_incar,
        'KPOINTS': check_kpoints,
        'POTCAR': check_potcar
    }
    
    all_ok = True
    for filename, checker in files.items():
        if not checker(filename):
            all_ok = False
        print()
    
    print("=" * 50)
    if all_ok:
        print("✅ 所有文件检查通过！可以提交计算！")
    else:
        print("❌ 部分文件有问题，请检查！")
    print("=" * 50)

if __name__ == "__main__":
    main()
```

**运行检查**:
```bash
python3 check_files.py
```

**输出示例**:
```
==================================================
VASP 输入文件检查
==================================================

✅ POSCAR 存在
   注释：Si diamond structure
   晶格常数：5.431
   元素：Si
   原子数：8
   ✅ 原子数匹配

✅ INCAR 存在
   ✅ ENCUT 已设置
   ✅ ISMEAR 已设置
   ✅ SIGMA 已设置
   ✅ IBRION 已设置
   ✅ NSW 已设置

✅ KPOINTS 存在
   注释：Si k-points
   生成方式：Monkhorst-Pack
   网格：6 6 6

✅ POTCAR 存在
   元素数量：1

==================================================
✅ 所有文件检查通过！可以提交计算！
==================================================
```

---

## 五、提交计算

### 5.1 本地运行

**单核运行**:
```bash
vasp_std > log.txt 2>&1
```

**后台运行**:
```bash
nohup vasp_std > log.txt 2>&1 &
```

**查看进程**:
```bash
ps aux | grep vasp
```

### 5.2 超算提交（SLURM）

**创建提交脚本**:
```bash
vim submit.sh
```

**输入**:
```bash
#!/bin/bash
#SBATCH -J Si_calc
#SBATCH -p normal
#SBATCH -N 1
#SBATCH --ntasks-per-node=8
#SBATCH --time=1:00:00

cd $SLURM_SUBMIT_DIR

# 加载 VASP 模块
module load vasp/5.4.4

# 运行 VASP
mpirun -np 8 vasp_std > log.txt 2>&1
```

**参数说明**:
- `-J Si_calc`: 任务名称
- `-p normal`: 分区名称
- `-N 1`: 节点数
- `--ntasks-per-node=8`: 每节点 8 个任务
- `--time=1:00:00`: 最大时间 1 小时

**提交计算**:
```bash
chmod +x submit.sh
sbatch submit.sh
```

**输出**:
```
Submitted batch job 1234567
```

### 5.3 查看任务状态

```bash
# 查看自己的任务
squeue -u $USER
```

**输出示例**:
```
  JOBID PARTITION     NAME     USER ST       TIME  NODES NODELIST(REASON)
1234567    normal  Si_calc  username  R       0:30      1 node001
```

**状态说明**:
- `R`: Running（运行中）
- `PD`: Pending（排队中）
- `CG`: Completing（完成中）
- `F`: Failed（失败）

**查看详细信息**:
```bash
scontrol show job 1234567
```

---

## 六、监控计算

### 6.1 查看日志

**实时查看**:
```bash
tail -f log.txt
```

**查看最后 100 行**:
```bash
tail -100 log.txt
```

### 6.2 正常输出

**计算开始**:
```
 running on   8 total cores
 distrk:  each k-point on    8 cores,    1 groups
 distr1:     1 nodes
```

**读取赝势**:
```
 POTCAR: PAW_PBE Si 04Jan2002
```

**K 点信息**:
```
 k-points in reciprocal lattice and weights
   0.08333  0.08333  0.08333  0.015625
   ...
```

**SCF 迭代**:
```
 DAV:   1    -0.108537200000E+02   -0.10854E+02   -0.10854E+02
 DAV:   2    -0.108537200000E+02   -0.30900E-03   -0.30900E-03
 ...
```

**收敛标志**:
```
 reached required accuracy - stopping structural energy minimisation
```

### 6.3 检查收敛

**查看 SCF 收敛**:
```bash
grep "convergence" OUTCAR
```

**查看能量**:
```bash
grep "free energy" OSZICAR
```

**查看迭代步数**:
```bash
grep "DAV:" OSZICAR | wc -l
```

### 6.4 常见问题

**问题 1: 任务排队**
```bash
squeue -u $USER
# ST=PD 表示排队
```

**解决**: 等待或选择其他分区

**问题 2: 任务失败**
```bash
# 查看错误
tail -100 OUTCAR
grep -i error OUTCAR
```

**问题 3: 计算慢**
- 检查核心数分配
- 检查内存使用
- 优化计算参数

---

## 七、分析结果

### 7.1 主要输出文件

```bash
ls -lh OUTCAR OSZICAR CONTCAR vasprun.xml
```

**文件说明**:
| 文件 | 内容 | 大小 |
|------|------|------|
| OUTCAR | 详细输出 | ~1 MB |
| OSZICAR | 能量汇总 | ~10 KB |
| CONTCAR | 最终结构 | ~1 KB |
| vasprun.xml | XML 输出 | ~500 KB |

### 7.2 提取总能量

**从 OSZICAR**:
```bash
cat OSZICAR
```

**输出**:
```
       1 F= -.10853720E+02 E0= -.10853720E+02  d E =-.108537E+02
```

**从 OUTCAR**:
```bash
grep "E0=" OUTCAR | tail -1
```

**输出**:
```
 energy without  entropy =    -108.53720000 eV
```

**每个原子的能量**:
```bash
python3 -c "print(-108.5372 / 8)"
```

**输出**:
```
-13.56715
```

### 7.3 检查收敛

**电子步收敛**:
```bash
grep "reached required accuracy" OUTCAR
```

**输出**:
```
 reached required accuracy - stopping structural energy minimisation
```

**查看迭代历史**:
```bash
grep "DAV:" OSZICAR
```

**输出**:
```
 DAV:   1    -0.10823400E+02   -0.10823E+02   -0.10823E+02
 DAV:   2    -0.10845600E+02   -0.22200E-01   -0.22200E-01
 DAV:   3    -0.10851200E+02   -0.56000E-02   -0.56000E-02
 DAV:   4    -0.10853100E+02   -0.19000E-02   -0.19000E-02
 DAV:   5    -0.10853600E+02   -0.50000E-03   -0.50000E-03
 DAV:   6    -0.10853700E+02   -0.10000E-03   -0.10000E-03
 DAV:   7    -0.10853720E+02   -0.20000E-04   -0.20000E-04
```

### 7.4 计算统计

**计算时间**:
```bash
grep "Total CPU" OUTCAR
```

**输出**:
```
 Total CPU time in seconds:     120.5
```

**内存使用**:
```bash
grep "memory" OUTCAR | tail -1
```

**K 点数**:
```bash
grep "k-points" OUTCAR | head -1
```

### 7.5 验证结果

**能量合理性**:
- Si 晶体单点能：约 -108.5 eV（8 原子）
- 每个原子：约 -13.6 eV
- 如果偏差 > 1 eV/atom，检查参数

**收敛性**:
- 电子步 < 20 步：正常
- 电子步 > 50 步：可能有问题

**计算时间**:
- 8 核单点能：约 1-2 分钟
- 如果 > 10 分钟，检查参数

---

## 八、结果可视化

### 8.1 提取能量收敛

创建 `analyze_scf.py`:

```python
#!/usr/bin/env python3
"""
分析 SCF 收敛
"""

import matplotlib.pyplot as plt

def extract_scf_convergence(filename):
    """从 OSZICAR 提取 SCF 收敛数据"""
    steps = []
    energies = []
    deltas = []
    
    with open(filename, 'r') as f:
        for line in f:
            if 'E0=' in line and 'DAV:' in line:
                parts = line.split()
                step = int(parts[1])
                energy = float(parts[4])
                delta = float(parts[6])
                
                steps.append(step)
                energies.append(energy)
                deltas.append(abs(delta))
    
    return steps, energies, deltas

def plot_convergence(steps, energies, deltas):
    """绘制收敛曲线"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # 能量收敛
    ax1.plot(steps, energies, 'o-', linewidth=2, markersize=8)
    ax1.set_xlabel('SCF Step', fontsize=12)
    ax1.set_ylabel('Energy (eV)', fontsize=12)
    ax1.set_title('Energy Convergence', fontsize=14)
    ax1.grid(True, alpha=0.3)
    
    # 能量变化
    ax2.semilogy(steps[1:], deltas[1:], 's-', linewidth=2, markersize=8, color='red')
    ax2.axhline(y=1e-6, color='green', linestyle='--', label='Convergence threshold')
    ax2.set_xlabel('SCF Step', fontsize=12)
    ax2.set_ylabel('|ΔE| (eV)', fontsize=12)
    ax2.set_title('Energy Change', fontsize=14)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('scf_convergence.png', dpi=300)
    plt.show()

if __name__ == "__main__":
    steps, energies, deltas = extract_scf_convergence('OSZICAR')
    
    print(f"SCF 收敛分析:")
    print(f"  总步数：{len(steps)}")
    print(f"  初始能量：{energies[0]:.6f} eV")
    print(f"  最终能量：{energies[-1]:.6f} eV")
    print(f"  能量变化：{abs(energies[-1] - energies[0]):.6f} eV")
    
    plot_convergence(steps, energies, deltas)
```

**运行**:
```bash
python3 analyze_scf.py
```

### 8.2 查看结构

**使用 VESTA**:
```bash
vesta CONTCAR
```

**比较输入输出**:
```bash
diff POSCAR CONTCAR
```

对于单点能计算，两者应该完全相同！

---

## 九、常见问题排查

### 9.1 SCF 不收敛

**现象**: 超过 NELM 步仍未收敛

**解决方案**:

**1. 减小混合参数**:
```vasp
MIXING_BETA = 0.2
```

**2. 增加最大步数**:
```vasp
NELM = 200
```

**3. 更换混合方法**:
```vasp
IMIX = 3    # Broyden 混合
```

### 9.2 内存不足

**现象**: 任务被杀死（Killed）

**解决方案**:
- 减少核心数
- 增加内存申请
- 优化参数（减小 ENCUT）

### 9.3 能量异常

**现象**: 能量与预期偏差大

**排查步骤**:
1. 检查 POSCAR 结构
2. 检查 ENCUT 设置
3. 检查 POTCAR 赝势
4. 检查 K 点密度

---

## 十、总结

### 10.1 计算流程

```
准备环境 → 创建文件 → 检查文件 → 提交计算 → 监控进度 → 分析结果
```

### 10.2 关键技巧

- ✅ 总是检查输入文件
- ✅ 实时监控计算日志
- ✅ 验证结果合理性
- ✅ 保存所有输出文件

### 10.3 下节课预告

**第五课**: 结构优化计算
- 结构优化原理
- 参数设置详解
- 收敛性判断
- 结果分析

---

## 十一、课后练习

### 基础题（必做）

1. **文件检查**: 编写一个脚本，检查四个输入文件是否存在且格式正确。

2. **提交计算**: 写出在本地和超算上提交 VASP 计算的命令。

3. **结果分析**: 如何从 OUTCAR 中提取总能量？写出命令。

4. **收敛判断**: 如何判断 SCF 计算是否收敛？有哪些标志？

5. **错误排查**: 如果计算立即失败，前三个检查步骤是什么？

### 思考题（选做）

1. **参数优化**: 如果 SCF 需要 50 步才收敛，如何优化参数？

2. **结果验证**: 如何验证计算结果的合理性？有哪些参考值？

### 实践题（预习）

1. **实际计算**: 在本地或超算上运行 Si 晶体的单点能计算。

2. **结果分析**: 提取能量、收敛信息，并绘制收敛曲线。

---

**文档版本**: v1.0  
**创建日期**: 2026-05-06  
**字数**: 约 9,800 字  
**状态**: ✅ 完成
