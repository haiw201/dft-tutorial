# 机器学习与 DFT 结合

## 课程概述

**课程名称**: 机器学习与 DFT 结合
**课程类型**: 前沿专题课
**预计课时**: 55 分钟
**学习目标**: 理解机器学习与 DFT 结合的基本原理，掌握常用机器学习势函数和性质预测方法
**前置知识**: DFT 基础、Python 基础、统计学习入门

---

## 一、机器学习基础

### 1.1 机器学习简介

**机器学习（Machine Learning）** 是人工智能的一个分支，通过让计算机从数据中学习规律，实现预测和决策。机器学习正在深刻改变材料科学研究范式。

**机器学习 vs DFT 对比**：

| 特性 | 传统 DFT | 机器学习 |
|------|---------|---------|
| **计算精度** | 高（第一性原理） | 可接近 DFT |
| **计算速度** | 慢（秒-分钟/原子） | 快（毫秒/原子） |
| **计算规模** | 受限于 ~1000 原子 | 可扩展到百万原子 |
| **可解释性** | 强（物理明确） | 较弱（黑箱） |
| **数据需求** | 无需训练数据 | 需要大量训练数据 |
| **适用范围** | 通用 | 取决于训练数据 |

### 1.2 机器学习类型

**监督学习（Supervised Learning）**：
- 从标注数据学习输入-输出映射
- 用于预测材料性质
- 示例：随机森林、神经网络

**无监督学习（Unsupervised Learning）**：
- 从无标注数据发现模式
- 用于材料分类和聚类
- 示例：PCA、聚类分析

**强化学习（Reinforcement Learning）**：
- 通过与环境交互学习最优策略
- 用于自主材料设计
- 示例：分子生成

### 1.3 机器学习流程

```
┌──────────────────────────────────────────────────────────────────┐
│                     机器学习流程                                    │
└──────────────────────────────────────────────────────────────────┘

     ┌──────────┐
     │ 数据收集  │  ← DFT 计算数据库、实验数据
     └────┬─────┘
          ↓
     ┌──────────┐
     │ 特征工程  │  ← 结构编码、描述符设计
     └────┬─────┘
          ↓
     ┌──────────┐
     │ 模型训练  │  ← 选择算法、调参
     └────┬─────┘
          ↓
     ┌──────────┐
     │ 评估验证  │  ← 交叉验证、测试集
     └────┬─────┘
          ↓
     ┌──────────┐
     │ 预测应用  │  ← 新材料预测
     └──────────┘
```

---

## 二、机器学习在 DFT 中的应用

### 2.1 应用领域

| 应用领域 | 具体内容 | 优势 |
|---------|---------|------|
| **势函数拟合** | 神经网络势函数 | 比 DFT 快 1000 倍 |
| **性质预测** | 带隙、介电常数等 | 秒级预测 |
| **结构搜索** | 全局优化、分子设计 | 高效探索 |
| **数据挖掘** | 发现隐藏规律 | 从大数据中学习 |
| **不确定性量化** | 预测误差估计 | 可靠性评估 |

### 2.2 常用数据库

| 数据库 | 数据量 | 内容 | 获取方式 |
|--------|--------|------|---------|
| Materials Project | 15 万+ | DFT 计算 | API |
| AFLOW | 50 万+ | DFT 计算 | 下载 |
| OQMD | 100 万+ | DFT 计算 | API |
| JARVIS | 5 万+ | DFT + ML | 下载 |
| NOMAD | 200 万+ | 多种计算 | 注册 |

### 2.3 特征工程

**特征（Feature）** 是描述材料属性的数字表示。

**原子特征**：

| 特征 | 说明 | 单位 |
|------|------|------|
| 电负性 | 原子吸引电子能力 | eV |
| 原子半径 | 原子大小 | Å |
| 价电子数 | 最外层电子数 | - |
| 原子质量 | 原子质量 | amu |
| 离子半径 | 离子大小 | Å |

**结构特征**：

| 特征 | 说明 |
|------|------|
| 晶格参数 | a, b, c, α, β, γ |
| 原子密度 | 原子数/体积 |
| 体积模量估计 | 从元素性质估算 |
| 键合特征 | 键长、键角分布 |

**描述符（Descriptor）**：

```python
# 使用 matminer 进行特征工程
from matminer.featurizers.composition import ElementProperty

# 元素属性特征
ep_feat = ElementProperty()
features = ep_feat.featurize(composition)
```

---

## 三、势函数与原子间相互作用

### 3.1 经典势函数回顾

**势函数（Potential）** 描述原子间相互作用的数学模型。

**Lennard-Jones 势**：
```
V(r) = 4ε[(σ/r)^12 - (σ/r)^6]

其中：
- ε: 势阱深度
- σ: 平衡距离
```

**EAM（Embedded Atom Method）**：
```
E = ΣF_i(ρ_i) + Σφ_ij(r_ij)

其中：
- F: 嵌入能
- ρ: 电子密度
- φ: 对势
```

### 3.2 机器学习势函数

**机器学习势函数（ML Potential）** 用神经网络拟合势能面。

**核心思想**：
```
原子坐标 → 描述符 → 神经网络 → 能量和力
```

**与经典势函数的区别**：
- 不需要解析形式
- 可以描述复杂电子效应
- 精度接近 DFT
- 速度比 DFT 快 1000 倍

### 3.3 描述符设计

**描述符（Descriptor）** 将原子环境转为数学表示。

**好的描述符应满足**：
1. 旋转平移不变性
2. 置换不变性（相同原子不可区分）
3. 唯一性（不同结构不同表示）
4. 计算效率

**常见描述符**：

| 描述符 | 说明 | 特点 |
|--------|------|------|
| 角度特征 | 键角分布 | 简单 |
| 径向分布 | 原子距离分布 | 有效 |
| SOAP | 旋转不变原子环境 | 理论严谨 |
| AtomGLab | 图神经网络 | 端到端 |

---

## 四、代表性机器学习力场

### 4.1 DeepMD

**DeepMD** 由北京大学开发，是最早的深度学习势函数之一。

**网络结构**：
```
原子坐标 → 嵌入网络 → 描述符 → 反对称网络 → 能量
         (filter)    (embedding)
```

**安装**：
```bash
pip install deepmd
```

**训练数据准备**：
```python
import dpdata

# 从 VASP 结果准备训练数据
system = dpdata.LabeledSystem("OUTCAR", fmt="vasp/poscar")
system.to("training_data/", fmt="deepmd")
```

**训练输入**：
```json
{
    "model": {
        "type_map": ["H", "C", "N", "O"],
        "descriptor": {
            "type": "se_e2_r",
            "rcut": 6.0,
            "sel": [120, 120, 120, 120]
        },
        "fitting_net": {
            "type": "ener",
            "n_neuron": [120, 120, 120]
        }
    },
    "learning_rate": {
        "type": "exp",
        "start_lr": 1e-3,
        "decay_steps": 1000
    },
    "loss": {
        "pref_energy": 1.0,
        "pref_force": 100.0
    }
}
```

**训练**：
```bash
dp train input.json
```

**验证**：
```bash
dp test -m model.pb -s test_data
```

### 4.2 NEP

**NEP（NeuroEvolution Potential）** 由南方科技大学开发。

**特点**：
- GPU 加速
- 训练速度快
- 5-10 倍加速比

**安装**：
```bash
# 从 GitHub 编译
git clone https://github.com/bjm126/nep.git
cd nep && mkdir build && cd build
cmake ..
make
```

**训练输入**：
```
nep 10 1                    # 10 层网络，1 个隐藏层
potential_type sc           # 监督学习
model_dirname md            # 模型目录
cutoff 6.0                  # 截断半径
population 5                # 进化种群
generation 1000             # 最大代数
```

**运行分子动力学**：
```bash
# 使用 LAMMPS
lmp < in.nep
```

### 4.3 CHGNet

**CHGNet（Crystal Hamiltonian Graph Neural Network）** 由加州大学伯克利开发。

**特点**：
- 预训练模型
- 通用性强
- 可预测多种性质

**安装**：
```bash
pip install chgnet
```

**使用示例**：
```python
from chgnet.model import CHGNet

# 加载预训练模型
model = CHGNet.load()

# 预测
from pymatgen.core import Structure

structure = Structure.from_file("POSCAR")
prediction = model.predict_structure(structure)

print(f"能量: {prediction['energy']:.4f} eV/atom")
print(f"力: {prediction['forces']}")
print(f"应力: {prediction['stress']}")
```

**可用性质**：
- 能量（必须）
- 力（必须）
- 应力（可选）
- 带隙（可学习）
- 磁性（可学习）

### 4.4 其他工具对比

| 工具 | 开发者 | 特点 | 适用场景 |
|------|--------|------|---------|
| DeepMD | 北京大学 | 开创性、成熟 | 通用 |
| NEP | 南科大 | 速度快 | MD 模拟 |
| CHGNet | 伯克利 | 预训练模型 | 快速预测 |
| MACE | 剑桥 | 等变网络 | 高精度 |
| GEMNet | - | 图网络 | 通用 |
| Equivariant | - | 等变 | 精确 |

---

## 五、性质预测模型

### 5.1 监督学习预测

**使用监督学习预测材料性质**。

**常用算法**：

| 算法 | 特点 | 适用场景 |
|------|------|---------|
| 随机森林 | 鲁棒、可解释 | 回归、分类 |
| GBDT | 精度高 | 表格数据 |
| 神经网络 | 可学习复杂模式 | 图像、序列 |
| 图神经网络 | 直接处理结构 | 材料结构 |

**示例：使用随机森林预测带隙**：
```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import pandas as pd

# 准备数据
df = pd.read_csv("materials_data.csv")
X = df[["composition", "density", "volume"]]
y = df["band_gap"]

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)

# 训练
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估
from sklearn.metrics import mean_squared_error, r2_score
print(f"RMSE: {mean_squared_error(y_test, y_pred, squared=False):.3f}")
print(f"R²: {r2_score(y_test, y_pred):.3f}")
```

### 5.2 图神经网络

**图神经网络（GNN）** 直接处理材料结构图。

**CGCNN（Crystal Graph Convolutional Neural Network）**：
```python
from cgcnn.model import CrystalGraphConvNet

# 创建模型
model = CrystalGraphConvNet(
    atom_fea_len=64,
    n_conv=3,
    h_fea_len=64,
    n_h=2
)

# 训练
# ...
```

**MEGNet**：
```python
from megnet.models import MEGNetModel

model = MEGNetModel(
    n_target=1,
    lr=1e-3,
    n_epochs=100
)

# 训练
model.train(train_data, val_data)

# 预测
predictions = model.predict(structures)
```

### 5.3 模型评估

**常用评估指标**：

| 指标 | 公式 | 说明 |
|------|------|------|
| MAE | Σ|y-ŷ|/n | 平均绝对误差 |
| RMSE | √(Σ(y-ŷ)²/n) | 均方根误差 |
| R² | 1 - Σ(y-ŷ)²/Σ(y-ȳ)² | 决定系数 |
| MAPE | Σ|y-ŷ|/|y|/n | 平均百分比误差 |

**交叉验证**：
```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(
    model, X, y,
    cv=5,
    scoring="neg_mean_squared_error"
)
print(f"CV RMSE: {-scores.mean():.3f} (+/- {scores.std():.3f})")
```

---

## 六、主动学习工作流

### 6.1 主动学习概念

**主动学习（Active Learning）** 是机器学习的一个分支，通过智能选择最有价值的样本进行标注，提高模型效率。

**工作流程**：
```
初始训练集 → 训练模型 → 预测新结构
                ↓
         不确定性高的结构
                ↓
           DFT 计算标注
                ↓
           加入训练集 → (循环)
```

### 6.2 不确定性量化

**关键**：识别模型不确定性高的结构。

**方法**：
- MC Dropout
- 集成方法
- 距离基方法

```python
# 使用 CHGNet 的不确定性估计
prediction = model.predict_structure(
    structure,
    return_error=True  # 返回不确定性
)

print(f"能量不确定性: {prediction['energy_uncertainty']:.4f}")
```

### 6.3 自适应采样

```python
#!/usr/bin/env python3
"""
主动学习工作流示例
"""

from chgnet.model import CHGNet
import numpy as np

def active_learning_workflow(
    initial_structures,
    candidate_structures,
    n_iterations=5,
    n_samples_per_iter=100
):
    """主动学习循环"""

    # 1. 初始训练集
    train_structures = initial_structures.copy()
    model = CHGNet.load()

    for iteration in range(n_iterations):
        print(f"\n=== 迭代 {iteration + 1} ===")

        # 2. 预测候选结构
        uncertainties = []
        for struct in candidate_structures:
            pred = model.predict_structure(struct, return_error=True)
            uncertainties.append(pred['energy_uncertainty'])

        # 3. 选择不确定性最高的结构
        indices = np.argsort(uncertainties)[-n_samples_per_iter:]
        selected = [candidate_structures[i] for i in indices]

        # 4. DFT 计算标注（这里模拟）
        # new_labels = compute_dft(selected)

        # 5. 加入训练集
        train_structures.extend(selected)

        # 6. 重新训练
        # model.retrain(train_structures)

        # 7. 移除已选择的候选
        candidate_structures = [
            s for i, s in enumerate(candidate_structures)
            if i not in indices
        ]

    return model

if __name__ == "__main__":
    print("主动学习工作流")
```

---

## 七、实用脚本模板

### 7.1 CHGNet 预测脚本

```python
#!/usr/bin/env python3
"""
使用 CHGNet 批量预测材料性质
"""

from chgnet.model import CHGNet
from pymatgen.core import Structure
import pandas as pd
import os

def batch_predict(structure_files):
    """批量预测"""
    model = CHGNet.load()

    results = []

    for i, file in enumerate(structure_files):
        try:
            struct = Structure.from_file(file)

            pred = model.predict_structure(struct)

            results.append({
                "file": file,
                "formula": struct.composition.formula,
                "energy": pred["energy"],
                "energy_uncertainty": pred.get("energy_uncertainty", None),
                "magmom": pred.get("magmom", None)
            })

            if (i + 1) % 10 == 0:
                print(f"已处理 {i + 1}/{len(structure_files)}")

        except Exception as e:
            print(f"处理 {file} 失败: {e}")

    return pd.DataFrame(results)

if __name__ == "__main__":
    # 获取所有 POSCAR 文件
    files = [f for f in os.listdir("./structures") if f.startswith("POSCAR")]

    # 预测
    df = batch_predict([f"./structures/{f}" for f in files])

    # 保存
    df.to_csv("chgnet_predictions.csv", index=False)

    print(df.head())
```

### 7.2 DeepMD 数据准备脚本

```python
#!/usr/bin/env python3
"""
准备 DeepMD 训练数据
"""

import dpdata
import os

def prepare_deepmd_data(
    calc_dirs,
    output_dir="training_data",
    fmt="vasp/poscar"
):
    """批量准备训练数据"""

    systems = []

    for calc_dir in calc_dirs:
        outcar = os.path.join(calc_dir, "OUTCAR")

        if not os.path.exists(outcar):
            print(f"跳过 {calc_dir} (无 OUTCAR)")
            continue

        try:
            system = dpdata.LabeledSystem(outcar, fmt=fmt)
            systems.append(system)
            print(f"添加 {calc_dir}: {system.get_num_atoms()} 原子")
        except Exception as e:
            print(f"处理 {calc_dir} 失败: {e}")

    # 合并
    if systems:
        combined = systems[0]
        for s in systems[1:]:
            combined.append(s)

        # 保存
        combined.to(output_dir, fmt="deepmd")
        print(f"\n保存 {len(combined)} 个构型到 {output_dir}")

if __name__ == "__main__":
    calc_dirs = [f"calculations/calc_{i:03d}" for i in range(100)]
    prepare_deepmd_data(calc_dirs)
```

### 7.3 性质预测脚本

```python
#!/usr/bin/env python3
"""
使用多种方法预测材料性质
"""

from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
import pandas as pd
import numpy as np

def train_and_predict(X_train, y_train, X_test, methods=["rf", "gbdt", "nn"]):
    """多种方法预测"""

    predictions = {}

    if "rf" in methods:
        rf = RandomForestRegressor(n_estimators=100, random_state=42)
        rf.fit(X_train, y_train)
        predictions["RF"] = rf.predict(X_test)

    if "gbdt" in methods:
        gbdt = GradientBoostingRegressor(n_estimators=100, random_state=42)
        gbdt.fit(X_train, y_train)
        predictions["GBDT"] = gbdt.predict(X_test)

    if "nn" in methods:
        nn = MLPRegressor(hidden_layer_sizes=(100, 50), max_iter=500)
        nn.fit(X_train, y_train)
        predictions["NN"] = nn.predict(X_test)

    # 集成预测
    if len(methods) > 1:
        predictions["Ensemble"] = np.mean(list(predictions.values()), axis=0)

    return predictions

if __name__ == "__main__":
    # 示例数据
    X_train = pd.read_csv("features_train.csv")
    y_train = pd.read_csv("target_train.csv")
    X_test = pd.read_csv("features_test.csv")

    preds = train_and_predict(X_train, y_train, X_test)

    for method, pred in preds.items():
        print(f"{method}: {pred[:5]}")
```

---

## 八、最佳实践

### 8.1 数据质量

**关键原则**：
- 数据质量比数量更重要
- 确保 DFT 计算收敛
- 验证数据合理性
- 平衡正负样本

**数据清洗**：
```python
# 移除异常值
df = df[np.abs(df["energy_per_atom"] - df["energy_per_atom"].mean()) < 3 * df["energy_per_atom"].std()]

# 移除重复
df = df.drop_duplicates(subset=["composition"])
```

### 8.2 模型选择

**原则**：
- 简单模型优先
- 考虑可解释性
- 交叉验证选择

| 场景 | 推荐方法 |
|------|---------|
| 快速筛选 | 随机森林 |
| 高精度 | 图神经网络 |
| 可解释性 | 线性模型 |
| 不确定性 | 贝叶斯方法 |

### 8.3 检查清单

**数据准备**：
- [ ] 数据量充足（> 1000 样本）
- [ ] DFT 计算收敛
- [ ] 无明显异常值
- [ ] 训练/测试集划分合理

**模型训练**：
- [ ] 交叉验证
- [ ] 超参数调优
- [ ] 过拟合检查
- [ ] 不确定性估计

**应用预测**：
- [ ] 预测分布检查
- [ ] 与已知数据对比
- [ ] 不确定性合理

---

## 总结

本课程介绍了机器学习与 DFT 结合的方法。核心要点：

1. **机器学习基础**：监督学习、无监督学习、强化学习
2. **势函数**：机器学习势函数拟合势能面
3. **DeepMD**：深度学习势函数代表
4. **CHGNet**：图神经网络预训练模型
5. **性质预测**：从结构预测材料性质
6. **主动学习**：智能选择样本优化模型

掌握这些技术后，你可以将机器学习与 DFT 结合，进行更高效的材料研究！

---

**文档版本**: v1.0
**创建日期**: 2026-05-06
**状态**: ✅ 完成
