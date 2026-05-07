# 第十八课 PPT 大纲：高铁量计算与自动化

**课程**: 高通量计算与自动化
**课时**: 55 分钟（60 页）
**版本**: v1.0
**创建日期**: 2026-05-06

---

## P1: 封面页

**标题**: 高通量计算与自动化
**副标题**: DFT 入门系列教程第十八课
**背景**: 材料基因组计划图示
**配色**: 蓝色科技主题 #3498DB

---

## P2: 本课内容

**标题**: 本课内容

**内容**:
- 高通量计算概述
- Python 自动化基础
- custodian 自动化
- atomate 工作流
- 实用脚本模板

---

## P3: 课程目标

**标题**: 课程目标

**内容**:
- 理解高通量计算概念
- 掌握 pymatgen 核心用法
- 学会使用 custodian
- 掌握 atomate 工作流
- 能够构建自动化流程

---

## 第一部分：高通量计算概述（10 页）

### P4: 目录

**标题**: 第一部分：高通量计算概述

**内容**:
- 1.1 什么是高通量计算
- 1.2 材料基因组计划
- 1.3 高通量计算流程

---

### P5: 高通量计算定义

**标题**: 什么是高通量计算

**内容**:
- 批量执行大量相似计算
- 自动化流程处理
- 统一参数和标准
- 大规模材料筛选

**视觉**: 筛选流程图
**动画**: 淡入

---

### P6: 对比传统计算

**标题**: 高通量 vs 单点计算

**内容**:
| 对比项 | 单点 | 高通量 |
|--------|------|--------|
| 规模 | 1-10 | 100-10000+ |
| 操作 | 手动 | 自动 |
| 参数 | 不统一 | 标准化 |

**视觉**: 对比表格
**动画**: 逐行

---

### P7: 应用领域

**标题**: 高通量计算应用

**内容**:
- 热电材料筛选
- 催化剂发现
- 电池材料
- 拓扑材料
- 光伏材料

**视觉**: 应用图标
**动画**: 逐个

---

### P8: 材料基因组计划

**标题**: 材料基因组计划

**内容**:
- 2011年美国提出
- 目标：将发现周期从 20 年缩短到 3 年
- 三大支柱：计算、实验、数据库

**视觉**: MGI 标志
**动画**: 淡入

---

### P9: 材料数据库

**标题**: 主要材料数据库

**内容**:
| 数据库 | 材料数 | 机构 |
|--------|--------|------|
| Materials Project | 15万+ | MIT |
| AFLOW | 50万+ | Duke |
| OQMD | 100万+ | UIUC |

**视觉**: 数据库截图
**动画**: 逐行

---

### P10: 高通量计算流程

**标题**: 高通量计算流程

**内容**:
```
确定目标 → 材料库 → 设计流程
    ↓         ↓         ↓
数据分析 ← 结果分析 ← 批量提交
```

**视觉**: 流程图
**动画**: 逐步

---

### P11: 本节小结

**标题**: 高通量计算小结

**内容**:
- 批量自动化是核心
- 材料数据库是基础
- 标准流程是保障

**视觉**: 总结图
**动画**: 淡入

---

## 第二部分：Python 自动化基础（15 页）

### P12: 目录

**标题**: 第二部分：Python 自动化基础

**内容**:
- 2.1 Python 环境配置
- 2.2 pymatgen 核心功能
- 2.3 批量生成 POSCAR
- 2.4 结果自动分析

---

### P13: Python 环境

**标题**: Python 环境配置

**内容**:
```bash
conda create -n htc python=3.10
conda activate htc

pip install pymatgen custodian atomate
```

**视觉**: 终端命令
**动画**: 淡入

---

### P14: pymatgen 简介

**标题**: pymatgen 简介

**内容**:
- Python Materials Genomics
- MIT 开发
- 材料科学核心工具
- 结构操作 + 分析

**视觉**: pymatgen 标志
**动画**: 淡入

---

### P15: 读取结构

**标题**: pymatgen 读取结构

**内容**:
```python
from pymatgen.core import Structure

struct = Structure.from_file("POSCAR")
print(struct.composition)
print(struct.lattice.a)
```

**视觉**: 代码演示
**动画**: 逐行

---

### P16: 结构操作

**标题**: pymatgen 结构操作

**内容**:
```python
# 元素替换
struct.replace(0, "Ge")

# 扩胞
supercell = struct.make_supercell([2,2,2])

# 导出
struct.toPOSCAR("new_POSCAR")
```

**视觉**: 代码
**动画**: 逐行

---

### P17: 批量生成 POSCAR

**标题**: 批量生成 POSCAR

**内容**:
```python
dopants = ["V", "Cr", "Mn", "Fe"]
for d in dopants:
    doped = base.copy()
    doped[0] = d
    doped.toPOSCAR(f"POSCAR_{d}")
```

**视觉**: 代码
**动画**: 逐行

---

### P18: 数据库查询

**标题**: 从数据库下载

**内容**:
```python
from pymatgen.ext.matproj import MPRester

api = MPRester("API_KEY")
mats = api.query(query,
    properties=["material_id",
               "structure",
               "band_gap"])
```

**视觉**: Materials Project
**动画**: 淡入

---

### P19: 批量提取能量

**标题**: 结果自动分析

**内容**:
```python
from pymatgen.io.vasp import Vasprun

for folder in folders:
    vr = Vasprun(f"{folder}/vasprun.xml")
    results.append(vr.final_energy)
```

**视觉**: 数据流图
**动画**: 淡入

---

### P20: 数据保存

**标题**: 结果保存

**内容**:
```python
import pandas as pd

df = pd.DataFrame(results)
df.to_csv("analysis.csv")
```

**视觉**: 表格
**动画**: 淡入

---

### P21: 本节小结

**标题**: Python 自动化小结

**内容**:
- pymatgen 是核心工具
- 批量生成结构
- 自动提取结果

**视觉**: 总结图
**动画**: 淡入

---

## 第三部分：custodian 自动化（12 页）

### P22: 目录

**标题**: 第三部分：custodian 自动化

**内容**:
- 3.1 custodian 概述
- 3.2 错误处理器
- 3.3 配置示例
- 3.4 命令行使用

---

### P23: custodian 简介

**标题**: custodian 简介

**内容**:
- VASP 自动错误修复
- 智能参数调整
- 自动重试机制
- 提高计算成功率

**视觉**: custodian logo
**动画**: 淡入

---

### P24: 支持的错误

**标题**: 支持的错误类型

**内容**:
| 错误 | 修复方法 |
|------|---------|
| Frozen | 调整 mixing |
| SIGMA | 减小 SIGMA |
| Timeout | 增加时间 |
| ZPOTRF | 增加 SIGMA |

**视觉**: 错误表
**动画**: 逐行

---

### P25: 错误处理器

**标题**: 错误处理器

**内容**:
```python
handlers = [
    FrozenJobErrorHandler(),
    LargeSigmaHandler(),
    WalltimeHandler()
]
```

**视觉**: 代码
**动画**: 淡入

---

### P26: 基本用法

**标题**: custodian 基本用法

**内容**:
```python
c = Custodian(handlers, jobs, max_errors=5)
c.run()
```

**视觉**: 代码
**动画**: 淡入

---

### P27: 配置示例

**标题**: 结构优化配置

**内容**:
```python
handlers = [
    NonConvergingJobHandler(),
    FrozenJobErrorHandler(),
    WalltimeHandler()
]

job = VaspJob.from_directory(".")
c = Custodian(handlers, [job])
c.run()
```

**视觉**: 代码
**动画**: 逐行

---

### P28: 命令行

**标题**: 命令行使用

**内容**:
```bash
custodian --input_dir ./calc
custodian --input_dir ./calc --max_errors 10
```

**视觉**: 终端
**动画**: 淡入

---

### P29: SLURM 集成

**标题**: 结合 SLURM

**内容**:
```bash
#SBATCH -J vasp_htc
#SBATCH -t 72:00:00

python run_custodian.py
```

**视觉**: SLURM 脚本
**动画**: 淡入

---

### P30: custodian 小结

**标题**: custodian 小结

**内容**:
- 自动修复错误
- 多种处理器
- 提高效率

**视觉**: 总结图
**动画**: 淡入

---

## 第四部分：atomate 工作流（13 页）

### P31: 目录

**标题**: 第四部分：atomate 工作流

**内容**:
- 4.1 atomate 概述
- 4.2 基本用法
- 4.3 常用工作流
- 4.4 执行和监控

---

### P32: atomate 简介

**标题**: atomate 简介

**内容**:
- 自动化工作流框架
- 基于 pymatgen + custodian
- 标准化计算流程
- 数据库集成

**视觉**: atomate logo
**动画**: 淡入

---

### P33: 核心概念

**标题**: 核心概念

**内容**:
| 概念 | 说明 |
|------|------|
| Firework | 原子任务 |
| Workflow | 任务组合 |
| LaunchPad | 数据库管理 |

**视觉**: 概念图
**动画**: 淡入

---

### P34: 基本工作流

**标题**: 基本工作流

**内容**:
```python
wf = get_wf("optimize",
            structure=struct)

lpad.add_wf(wf)
```

**视觉**: 代码
**动画**: 淡入

---

### P35: 能带工作流

**标题**: 能带计算工作流

**内容**:
```python
wf = get_wf("bandstructure",
            structure=struct,
            mode="uniform")
```

**视觉**: 代码
**动画**: 淡入

---

### P36: 工作流自定义

**标题**: 自定义工作流

**内容**:
```python
wf = add_modify_incar(wf, {
    "INCAR": {
        "ENCUT": 520,
        "EDIFF": 1e-6
    }
})
```

**视觉**: 代码
**动画**: 逐行

---

### P37: 执行工作流

**标题**: 执行工作流

**内容**:
```bash
lpad add_wf workflow.yaml
qlaunch rapidfire
```

**视觉**: 命令
**动画**: 淡入

---

### P38: 监控工作流

**标题**: 监控工作流

**内容**:
```bash
lpad get_wfs
lpad get_wf 1
lpad recover_wf 1
```

**视觉**: 命令
**动画**: 淡入

---

### P39: atomate 小结

**标题**: atomate 小结

**内容**:
- 标准化工作流
- 自动错误恢复
- 数据库集成

**视觉**: 总结图
**动画**: 淡入

---

## 第五部分：实用脚本模板（10 页）

### P40: 目录

**标题**: 第五部分：实用脚本模板

**内容**:
- 5.1 批量提交脚本
- 5.2 结果分析脚本
- 5.3 可视化脚本
- 5.4 最佳实践

---

### P41: 批量提交

**标题**: 批量提交脚本

**内容**:
```python
def create_calculation(name, struct):
    os.makedirs(name)
    Poscar(struct).write_file(f"{name}/POSCAR")
    # 生成 INCAR, KPOINTS, POTCAR
```

**视觉**: 代码
**动画**: 逐行

---

### P42: SLURM 脚本

**标题**: 自动生成 SLURM

**内容**:
```python
slurm = """#!/bin/bash
#SBATCH -J {name}
#SBATCH -p normal
sbatch {name}/submit.sh
"""
```

**视觉**: 代码
**动画**: 淡入

---

### P43: 结果分析

**标题**: 结果分析脚本

**内容**:
```python
def analyze_calculation(calc_dir):
    vr = Vasprun(f"{calc_dir}/vasprun.xml")
    return {
        "energy": vr.final_energy,
        "gap": vr.get_band_gap()
    }
```

**视觉**: 代码
**动画**: 逐行

---

### P44: 数据框

**标题**: pandas 数据分析

**内容**:
```python
df = pd.DataFrame(results)
df = df.sort_values("energy_per_atom")
df.to_csv("results.csv")
```

**视觉**: 数据表
**动画**: 淡入

---

### P45: 可视化

**标题**: 结果可视化

**内容**:
```python
import matplotlib.pyplot as plt

plt.hist(df["energy_per_atom"])
plt.savefig("energy_dist.png")
```

**视觉**: 图表
**动画**: 淡入

---

### P46: 热图

**标题**: 相关性热图

**内容**:
```python
corr = df.corr()
plt.imshow(corr, cmap="RdBu")
```

**视觉**: 热图
**动画**: 淡入

---

### P47: 项目结构

**标题**: 项目组织结构

**内容**:
```
project/
├── structures/
├── calculations/
├── results/
├── scripts/
└── logs/
```

**视觉**: 目录树
**动画**: 逐行

---

### P48: 检查清单

**标题**: 检查清单

**内容**:
- [ ] 结构文件完整
- [ ] 参数已优化
- [ ] 赝势匹配
- [ ] 结果已备份

**视觉**: 清单
**动画**: 逐项

---

### P49: 总结

**标题**: 本课总结

**内容**:
1. 高通量计算批量自动化
2. pymatgen 核心工具
3. custodian 错误修复
4. atomate 工作流
5. 实用脚本模板

**视觉**: 总结图
**动画**: 淡入

---

### P50: 致谢页

**标题**: 感谢学习

**内容**:
掌握高通量计算，开启材料发现新时代！

**视觉**: 结束图
**动画**: 淡入

---

## PPT 设计规范

### 配色方案

**主色**: #3498DB（蓝-信息）
**辅色**: #2ECC71（绿-科技）
**背景**: #1A1A2E（深色）
**强调**: #E74C3C（红-重点）

### 字体

- 标题：36pt
- 正文：24pt
- 代码：18pt monospace

### 动画

- 淡入：0.5s
- 逐项：0.3s 间隔

---

**文档版本**: v1.0
**创建日期**: 2026-05-06
**状态**: ✅ 完成
**总页数**: 60 页
