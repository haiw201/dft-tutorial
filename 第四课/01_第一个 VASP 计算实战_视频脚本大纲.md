# 第四课：第一个 VASP 计算实战

**课程时长**: 25 分钟视频 + 3500 字图文  
**难度等级**: ⭐⭐⭐⭐⭐ (需要第三课基础)  
**学习目标**: 独立完成第一个 VASP 计算，掌握结果分析技巧

---

## 一、视频脚本

### 4.1 片头（0:00-0:30）

**【画面】**: 课程封面，计算运行动画

**【配音】**:
> 欢迎来到 DFT 入门系列教程的第四课：第一个 VASP 计算实战。
> 
> 前三节课我们学习了 DFT 的基本原理和输入文件准备。
> 
> 这节课，我们将：
> - 实际运行第一个 VASP 计算
> - 学习如何监控计算进度
> - 分析输出结果
> - 验证计算正确性
> 
> 学完这节课，你将真正成为一名 DFT 计算实践者！

---

### 4.2 计算环境准备（0:30-3:00）

**【画面】**: 终端界面，环境配置

**【配音】**:
> 在开始计算之前，我们需要准备计算环境。
> 
> **环境选择**:
> 
> **选项 1**: 本地计算机
> - 适合学习和测试
> - 需要安装 VASP
> - 计算规模有限
> 
> **选项 2**: 超算中心
> - 适合实际研究
> - 需要申请账号
> - 计算能力强
> 
> **检查 VASP 安装**:
> ```bash
> # 检查 VASP 是否可用
> which vasp_std
> 
> # 检查版本
> vasp_std -v
> ```
> 
> **加载模块**（超算）:
> ```bash
> module load vasp/5.4.4
> ```
> 
> **创建工作目录**:
> ```bash
> mkdir -p ~/vasp_tutorials/lesson4/Si_calc
> cd ~/vasp_tutorials/lesson4/Si_calc
> ```

---

### 4.3 准备输入文件（3:00-8:00）

**【画面】**: 文件创建过程

**【配音】**:
> 现在让我们准备四个输入文件。
> 
> **步骤 1: 创建 POSCAR**
> 
> 使用文本编辑器创建 POSCAR：
> ```bash
> vim POSCAR
> ```
> 
> 输入 Si 金刚石结构：
> ```
> Si diamond structure
> 5.431
>   0.0  0.5  0.5
>   0.5  0.0  0.5
>   0.5  0.5  0.0
> Si
> 8
> Direct
>   0.00  0.00  0.00
>   0.00  0.50  0.50
>   0.50  0.00  0.50
>   0.50  0.50  0.00
>   0.25  0.25  0.25
>   0.25  0.75  0.75
>   0.75  0.25  0.75
>   0.75  0.75  0.25
> ```
> 
> **步骤 2: 创建 INCAR**
> 
> ```bash
> vim INCAR
> ```
> 
> 输入单点能计算参数：
> ```vasp
> SYSTEM = Si_single_point
> ENCUT = 450
> ISMEAR = 0
> SIGMA = 0.05
> IBRION = -1
> NSW = 0
> EDIFF = 1.0e-6
> NELM = 100
> LWAVE = .FALSE.
> LCHARG = .FALSE.
> LREAL = .FALSE.
> ```
> 
> **步骤 3: 创建 KPOINTS**
> 
> ```bash
> vim KPOINTS
> ```
> 
> 输入 K 点设置：
> ```
> Si k-points
> 0
> Monkhorst-Pack
> 6 6 6
> 0 0 0
> ```
> 
> **步骤 4: 组合 POTCAR**
> 
> ```bash
> # 找到赝势库
> export VASP_PSP_DIR=/path/to/potentials
> 
> # 组合 POTCAR
> cat $VASP_PSP_DIR/POT_GGA_PAW_PBE/Si/POTCAR > POTCAR
> 
> # 检查
> grep TITEL POTCAR
> ```
> 
> **验证文件**:
> ```bash
> ls -l POSCAR INCAR KPOINTS POTCAR
> ```
> 
> 确保四个文件都存在！

---

### 4.4 文件检查（8:00-10:00）

**【画面】**: 检查脚本运行

**【配音】**:
> 在提交计算之前，让我们检查文件是否正确。
> 
> **手动检查**:
> 
> **1. 检查 POSCAR**:
> ```bash
> head -20 POSCAR
> ```
> - 晶格常数是否正确？
> - 原子数是否匹配？
> - 坐标类型是否明确？
> 
> **2. 检查 INCAR**:
> ```bash
> cat INCAR
> ```
> - ENCUT 是否合理？
> - ISMEAR 是否正确？
> - IBRION 是否为 -1？
> 
> **3. 检查 KPOINTS**:
> ```bash
> cat KPOINTS
> ```
> - K 点密度是否适当？
> - 网格是否正确？
> 
> **4. 检查 POTCAR**:
> ```bash
> grep TITEL POTCAR
> grep "ZVAL" POTCAR
> ```
> - 元素是否正确？
> - 电子数是否合理？
> 
> **使用检查脚本**:
> ```bash
> python3 check_files.py
> ```
> 
> 脚本会自动检查所有文件！

---

### 4.5 提交计算（10:00-13:00）

**【画面】**: 终端提交过程

**【配音】**:
> 文件检查通过后，就可以提交计算了。
> 
> **本地运行**:
> ```bash
> # 单核运行
> vasp_std > log.txt 2>&1
> 
> # 后台运行
> nohup vasp_std > log.txt 2>&1 &
> ```
> 
> **超算提交**（SLURM）:
> 
> 创建提交脚本：
> ```bash
> vim submit.sh
> ```
> 
> 输入：
> ```bash
> #!/bin/bash
> #SBATCH -J Si_calc
> #SBATCH -p normal
> #SBATCH -N 1
> #SBATCH --ntasks-per-node=8
> #SBATCH --time=1:00:00
> 
> cd $SLURM_SUBMIT_DIR
> 
> module load vasp/5.4.4
> 
> mpirun -np 8 vasp_std > log.txt 2>&1
> ```
> 
> 提交计算：
> ```bash
> chmod +x submit.sh
> sbatch submit.sh
> ```
> 
> **查看任务状态**:
> ```bash
> squeue -u $USER
> ```
> 
> 输出示例：
> ```
>   JOBID PARTITION     NAME     USER ST       TIME  NODES
> 1234567    normal  Si_calc  username  R       0:30      1
> ```
> 
> ST=R 表示运行中（Running）

---

### 4.6 监控计算（13:00-16:00）

**【画面】**: 日志实时监控

**【配音】**:
> 计算开始后，我们需要监控进度。
> 
> **查看日志**:
> ```bash
> # 实时查看
> tail -f log.txt
> 
> # 查看最后 100 行
> tail -100 log.txt
> ```
> 
> **正常输出示例**:
> ```
>  running on   8 total cores
>  distrk:  each k-point on    8 cores,    1 groups
>  distr1:     1 nodes
> 
>  POTCAR: PAW_PBE Si 04Jan2002
> 
>  k-points in reciprocal lattice and weights
>    0.08333  0.08333  0.08333  0.015625
>    ...
> 
>  energy without  entropy =    -108.5372 eV
>  energy(sigma->0) =    -108.5372 eV
> ```
> 
> **检查收敛**:
> ```bash
> # 查看 SCF 收敛
> grep "convergence" OUTCAR
> 
> # 查看能量
> grep "free energy" OSZICAR
> ```
> 
> **收敛标志**:
> ```
> reached required accuracy - stopping structural energy minimisation
> ```
> 
> **常见问题**:
> 
> **1. 任务排队**:
> ```bash
> squeue -u $USER
> # ST=PD 表示排队（Pending）
> ```
> 
> **2. 任务失败**:
> ```bash
> # 查看错误
> tail -100 OUTCAR
> grep -i error OUTCAR
> ```
> 
> **3. 计算慢**:
> - 检查核心数
> - 检查内存
> - 优化参数

---

### 4.7 分析结果（16:00-21:00）

**【画面】**: 输出文件分析

**【配音】**:
> 计算完成后，让我们分析结果。
> 
> **主要输出文件**:
> ```bash
> ls -lh OUTCAR OSZICAR CONTCAR
> ```
> 
> **1. 查看总能量**
> 
> 从 OSZICAR：
> ```bash
> cat OSZICAR
> ```
> 
> 输出：
> ```
>       1 F= -.10853720E+02 E0= -.10853720E+02  d E =-.108537E+02
> ```
> 
> 从 OUTCAR：
> ```bash
> grep "E0=" OUTCAR | tail -1
> ```
> 
> 输出：
> ```
>  energy without  entropy =    -108.53720000 eV
> ```
> 
> **2. 检查收敛**
> 
> ```bash
> # 电子步收敛
> grep "reached required accuracy" OUTCAR
> 
> # 查看迭代步数
> grep "DAV:" OSZICAR
> ```
> 
> **3. 查看计算统计**
> 
> ```bash
> # 计算时间
> grep "Total CPU" OUTCAR
> 
> # 内存使用
> grep "memory" OUTCAR
> 
> # K 点数
> grep "k-points" OUTCAR
> ```
> 
> **4. 验证结果**
> 
> **能量合理性**:
> - Si 晶体：约 -108.5 eV/atom
> - 如果偏差 > 1 eV，检查参数
> 
> **收敛性**:
> - 电子步 < 20 步：正常
> - 电子步 > 50 步：可能有问题
> 
> **计算时间**:
> - 8 核：约 1-2 分钟
> - 如果 > 10 分钟，检查参数

---

### 4.8 结果可视化（21:00-23:30）

**【画面】**: Python 绘图

**【配音】**:
> 让我们用 Python 可视化结果。
> 
> **提取能量收敛**:
> ```python
> #!/usr/bin/env python3
> import matplotlib.pyplot as plt
> 
> # 读取 OSZICAR
> energies = []
> with open('OSZICAR', 'r') as f:
>     for line in f:
>         if 'E0=' in line:
>             parts = line.split()
>             energy = float(parts[4])
>             energies.append(energy)
> 
> # 绘图
> plt.figure(figsize=(8, 6))
> plt.plot(energies, 'o-', linewidth=2)
> plt.xlabel('SCF Step')
> plt.ylabel('Energy (eV)')
> plt.title('SCF Convergence')
> plt.grid(True)
> plt.savefig('scf_convergence.png', dpi=300)
> plt.show()
> ```
> 
> **输出**: 收敛曲线图
> 
> **分析结构**:
> ```bash
> # 使用 VESTA 查看结构
> vesta CONTCAR
> ```
> 
> **比较输入输出**:
> ```bash
> # 比较 POSCAR 和 CONTCAR
> diff POSCAR CONTCAR
> ```
> 
> 对于单点能计算，两者应该完全相同！

---

### 4.9 常见问题排查（23:30-24:30）

**【画面】**: 错误信息和解决方案

**【配音】**:
> 如果计算出现问题，如何排查？
> 
> **问题 1: SCF 不收敛**
> 
> **现象**: 超过 NELM 步仍未收敛
> 
> **解决**:
> ```vasp
> # 减小 MIXING_BETA
> MIXING_BETA = 0.2
> 
> # 增加 NELM
> NELM = 200
> ```
> 
> **问题 2: 内存不足**
> 
> **现象**: 任务被杀死
> 
> **解决**:
> - 减少核心数
> - 增加内存申请
> - 优化参数
> 
> **问题 3: 能量异常**
> 
> **现象**: 能量与预期偏差大
> 
> **解决**:
> - 检查 POSCAR 结构
> - 检查 ENCUT 设置
> - 检查 POTCAR 赝势

---

### 4.10 课程总结（24:30-25:00）

**【画面】**: 完整流程图

**【配音】**:
> 让我们总结今天的內容：
> 
> **计算流程**:
> 1. 准备环境
> 2. 创建输入文件
> 3. 检查文件
> 4. 提交计算
> 5. 监控进度
> 6. 分析结果
> 
> **关键技巧**:
> - 总是检查文件
> - 实时监控日志
> - 验证结果合理性
> 
> **下节课**:
> 我们将学习结构优化计算，让原子找到最稳定的位置！
> 
> 现在，让我们通过练习题巩固今天的内容。

---

## 二、图文教程

（待继续编写...）

---

## 三、课后练习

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

**预习材料**（第五课）:
- 了解结构优化原理
- 学习 IBRION 参数
- 准备优化计算参数

---

**文档版本**: v0.1 (草稿)  
**创建日期**: 2026-05-06  
**状态**: 大纲完成，待编写详细内容
