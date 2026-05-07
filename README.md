# DFT 入门教程

**版本**: v1.1
**更新日期**: 2026-05-07

---

## 教程概述

本教程面向材料科学、化学、物理专业的学生和研究者，系统讲解密度泛函理论（DFT）的基础知识和 VASP 软件实战技能。

### 课程结构

| 课程 | 主题 | 状态 |
|------|------|------|
| 第 1-5 课 | DFT 基础理论 | ✅ 完成 |
| 第 6-10 课 | VASP 入门实战 | ✅ 完成 |
| 第 11-15 课 | 高级计算技能 | ✅ 完成 |
| 第 16-20 课 | 拓展与应用 | ✅ 完成 |

---

## 教程文件

### 核心文档

每个课程包含：
- `01_视频脚本大纲.md` - 视频录制脚本
- `02_完整教程.md` - 详细内容文档
- `03_PPT大纲.md` - PPT 制作大纲
- `04_PPT_幻灯片内容.md` - PPT 幻灯片内容
- `05_配套资源清单.md` - 相关资源
- `06_讲义详解.md` - 详细讲义内容

### 练习与作业

- `03_练习题答案.md` - 各课练习题及详细解答
- `练习题答案详解.md` - 跨课程练习题答案汇总

### 工具脚本

- **vasp_utils.py** - VASP 实用工具集
- **structure_builder.py** - 晶体结构 POSCAR 生成器
- **md_to_pptx.py** - Markdown 转 PPT 工具
- **batch_pptx.py** - 批量 PPT 生成脚本

---

## 课程内容一览

### 第一部分：DFT 基础理论（第 1-5 课）

| 课 | 主题 | 核心内容 |
|----|------|----------|
| 第 1 课 | 什么是 DFT？ | 计算材料科学概述、量子力学基础、DFT 核心思想 |
| 第 2 课 | DFT 基本原理 | Hohenberg-Kohn 定理、Kohn-Sham 方程、交换关联泛函 |
| 第 3 课 | DFT 计算流程 | VASP 输入文件、自洽计算、参数设置 |
| 第 4 课 | 第一个 VASP 计算 | 软件安装、简单计算演示、结果分析 |
| 第 5 课 | 结构优化计算 | 离子优化、晶格优化、收敛标准 |

### 第二部分：VASP 入门实战（第 6-10 课）

| 课 | 主题 | 核心内容 |
|----|------|----------|
| 第 6 课 | 能带结构计算 | 能带理论、高对称点、KPOINTS Line-mode |
| 第 7 课 | 态密度计算 | DOS 定义、总态密度、投影态密度 (PDOS) |
| 第 8 课 | 电荷密度分析 | 电荷密度计算、差分电荷密度、CHGCAR 分析 |
| 第 9 课 | 光学性质计算 | 复介电函数、光学吸收系数、反射率 |
| 第 10 课 | 磁性计算 | 自旋极化、磁矩计算、DFT+U |

### 第三部分：高级计算技能（第 11-15 课）

| 课 | 主题 | 核心内容 |
|----|------|----------|
| 第 11 课 | 缺陷计算 | 缺陷形成能、转变能级、载流子浓度 |
| 第 12 课 | 分子动力学 | AIMD、系综、NVT/NPT |
| 第 13 课 | 声子计算 | 声子谱、DFPT、热力学性质 |
| 第 14 课 | 热导率计算 | 热传导机制、声子散阻、ShengBTE |
| 第 15 课 | DFT 实战案例 | 研究流程、论文撰写、案例分析 |

### 第四部分：拓展与应用（第 16-20 课）

| 课 | 主题 | 核心内容 |
|----|------|----------|
| 第 16 课 | VASP 错误排查 | 常见错误、错误定位、解决方案 |
| 第 17 课 | 高性能计算 | SLURM 作业管理、集群使用、并行计算 |
| 第 18 课 | 高通量计算 | 批量计算、自动化脚本、数据分析 |
| 第 19 课 | 机器学习 + DFT | ML 势能面、主动学习、性质预测 |
| 第 20 课 | 课程总结 | 知识体系总览、进阶方向、持续学习 |

---

## 快速开始

### 1. 运行环境

```bash
# Python 依赖
pip install numpy matplotlib pymatgen

# VASP 5.4.4 或更高版本
# 参考服务器配置
```

### 2. 运行示例

**生成 POSCAR 文件**:
```bash
# 生成 Si 金刚石结构
python structure_builder.py --struct diamond --a 5.43 --element1 Si --output POSCAR_Si

# 生成 PbTiO3 钙钛矿
python structure_builder.py --struct pbtio3 --output POSCAR_PbTiO3
```

**使用 VASP 工具**:
```bash
# 生成 INCAR 文件
python vasp_utils.py incar --calc scf --func pbe --encut 520

# 绘制 DOS 图
python vasp_utils.py dos --input DOSCAR --output dos.png
```

---

## 工具使用指南

### vasp_utils.py

VASP 实用工具集，包含：

| 功能 | 命令 | 说明 |
|------|------|------|
| INCAR 生成 | `python vasp_utils.py incar` | 生成标准 INCAR |
| POSCAR 转换 | `python vasp_utils.py poscar` | 坐标格式转换 |
| DOS 绘图 | `python vasp_utils.py dos` | 绘制态密度图 |

### structure_builder.py

支持的晶体结构：

| 结构 | 命令 | 参数 |
|------|------|------|
| 简单立方 | `--struct sc` | --a |
| 体心立方 | `--struct bcc` | --a |
| 面心立方 | `--struct fcc` | --a |
| 金刚石 | `--struct diamond` | --a |
| 闪锌矿 | `--struct zincblende` | --a --e1 --e2 |
| 纤锌矿 | `--struct wurtzite` | --a --c --e1 --e2 |
| 岩盐 | `--struct nacl` | --a --e1 --e2 |
| 钙钛矿 | `--struct perovskite` | --a --e1 --e2 --e3 |
| PbTiO3 | `--struct pbtio3` | - |

---

## PPT 和讲义制作

### 制作流程

1. **编写幻灯片内容**: 编辑 `04_PPT_幻灯片内容.md`
2. **转换为 PPT**: 运行 `python content_to_pptx.py`
3. **生成批量 PPT**: 运行 `python batch_pptx.py`

### 文件命名规范

```
{课程名}/
├── 01_视频脚本大纲.md
├── 02_完整教程.md
├── 03_PPT大纲.md
├── 04_PPT_幻灯片内容.md
├── 05_配套资源清单.md
├── 06_讲义详解.md
├── {课程名}.pptx
└── {课程名}_PPT.pptx
```

---

## 常见问题

**Q: POSCAR 生成的结构不对怎么办？**
A: 检查晶格常数是否合理，参考实验值或文献。

**Q: 如何选择合适的泛函？**
A: 日常计算用 PBE；发高水平论文可测试多种泛函。

**Q: 结构优化不收敛怎么办？**
A: 参考第 16 课"计算错误排查手册"中的收敛问题章节。

**Q: 如何进行收敛性测试？**
A: 依次测试 ENCUT、K 点密度，直到结果稳定（能量差异 < 1 meV/atom）。

---

## 学习路径建议

### 入门路径
1. 第 1 课 → 第 5 课（基础理论）
2. 第 3-4 课（VASP 入门）
3. 第 6-10 课（核心技能）

### 进阶路径
1. 第 11-14 课（高级计算）
2. 第 15 课（实战案例）
3. 第 18-19 课（自动化与 ML）

### 补充内容
- 第 16 课（错误排查）- 遇到问题时查阅
- 第 17 课（高性能计算）- 大规模计算前学习

---

## 参考资源

- [VASP 官方文档](https://www.vasp.at/wiki/)
- [Pymatgen 文档](https://pymatgen.org/)
- [Materials Project](https://materialsproject.org/)
- [ShengBTE](http:// Shengbte.github.io/)
- [ASE (Atomic Simulation Environment)](https://wiki.fysik.dtu.dk/ase/)

---

## 更新日志

### v1.1 (2026-05-07)
- 添加第 4-10 课练习题答案
- 添加第 14-20 课练习题答案
- 更新 README 文件结构
- 添加 PPT 制作指南

### v1.0 (2026-05-06)
- 初始版本发布
- 完成全部 20 课核心内容

---

**联系方式**: [待添加]

**许可证**: MIT License
