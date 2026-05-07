#!/usr/bin/env python3
"""
VASP 计算实用工具集

包含:
- INCAR 生成器
- POSCAR 转换器
- 能带图绘制工具
- DOS 图绘制工具
- 结果批量处理工具

Author: AI Assistant
Date: 2026-05-06
"""

import os
import re
import argparse
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


class INCARGenerator:
    """INCAR 文件生成器"""

    CALCULATION_TYPES = {
        'scf': {
            'IBRION': -1,
            'NSW': 0,
            'EDIFF': 1e-6,
        },
        'relax': {
            'IBRION': 2,
            'NSW': 100,
            'EDIFF': 1e-5,
            'EDIFFG': -0.02,
        },
        'cell-relax': {
            'IBRION': 2,
            'NSW': 100,
            'EDIFF': 1e-5,
            'EDIFFG': -0.02,
            'ISIF': 3,
            'PSTRESS': 0,
        },
        'bands': {
            'IBRION': -1,
            'NSW': 0,
            'ICHARG': 11,
            'LORBIT': 11,
        },
        'md': {
            'IBRION': 0,
            'NSW': 10000,
            'EDIFF': 1e-5,
            'ISIF': 3,
            'SMASS': 0,
            'PREC': 'Normal',
        }
    }

    FUNCTIONAL_PRESETS = {
        'pbe': {'GGA': 'PE'},
        'pbesol': {'GGA': 'PS'},
        'lda': {'GGA': 'CA'},
        'scan': {'METAGGA': 'SCAN'},
        'hse06': {'LHFCALC': '.TRUE.', 'HFSCREEN': 0.2, 'AEXX': 0.25},
    }

    def __init__(self, calculation='scf', functional='pbe'):
        self.calculation = calculation
        self.functional = functional.lower()
        self.params = {}

        self._set_defaults()

    def _set_defaults(self):
        """设置默认参数"""
        self.params = {
            'SYSTEM': 'VASP Calculation',
            'ENCUT': 520,
            'ISMEAR': 0,
            'SIGMA': 0.05,
            'PREC': 'Accurate',
            'LREAL': 'Auto',
            'LWAVE': '.FALSE.',
            'LCHARG': '.FALSE.',
        }

        if self.calculation in self.CALCULATION_TYPES:
            self.params.update(self.CALCULATION_TYPES[self.calculation])

        if self.functional in self.FUNCTIONAL_PRESETS:
            self.params.update(self.FUNCTIONAL_PRESETS[self.functional])

    def set_param(self, key, value):
        """设置参数"""
        self.params[key] = value
        return self

    def set_params(self, **kwargs):
        """批量设置参数"""
        for key, value in kwargs.items():
            self.set_param(key, value)
        return self

    def generate(self):
        """生成 INCAR 内容"""
        lines = ['INPUT_PARAMETERS']

        for key, value in sorted(self.params.items()):
            if isinstance(value, str):
                lines.append(f'{key:20s}= {value}')
            elif isinstance(value, bool):
                lines.append(f'{key:20s}= {".TRUE." if value else ".FALSE."}')
            else:
                lines.append(f'{key:20s}= {value}')

        return '\n'.join(lines)

    def write(self, filename='INCAR'):
        """写入文件"""
        with open(filename, 'w', encoding='utf-8', newline='\n') as f:
            f.write(self.generate())
        print(f"INCAR 已写入: {filename}")

    def __str__(self):
        return self.generate()


class POSCARManager:
    """POSCAR 文件管理器"""

    def __init__(self, filename=None):
        self.filename = filename
        self.comment = ''
        self.scale = 1.0
        self.lattice = np.zeros((3, 3))
        self.atom_types = []
        self.natoms = []
        self.positions = []
        self.direct = True
        self.selective_dynamics = False

        if filename:
            self.read(filename)

    def read(self, filename):
        """读取 POSCAR 文件"""
        with open(filename, 'r') as f:
            lines = f.readlines()

        self.comment = lines[0].strip()
        self.scale = float(lines[1].strip())

        for i in range(3):
            self.lattice[i] = [float(x) for x in lines[2 + i].split()]

        tokens = lines[5].split()
        self.atom_types = tokens

        self.natoms = [int(x) for x in lines[6].split()]

        if lines[7][0].upper() == 'S':
            self.selective_dynamics = True
            coords_start = 9
            sel_dyn_line = lines[8]
        elif lines[7][0].upper() in ['D', 'C']:
            self.direct = lines[7][0].upper() == 'D'
            coords_start = 8
        else:
            coords_start = 8

        total_atoms = sum(self.natoms)
        self.positions = []

        for i in range(total_atoms):
            parts = lines[coords_start + i].split()[:3]
            self.positions.append([float(x) for x in parts])

        self.positions = np.array(self.positions)

    def write(self, filename):
        """写入 POSCAR 文件"""
        with open(filename, 'w', encoding='utf-8', newline='\n') as f:
            f.write(f"{self.comment}\n")
            f.write(f"{self.scale}\n")

            for i in range(3):
                f.write(f"  {self.lattice[i][0]:.8f}  {self.lattice[i][1]:.8f}  {self.lattice[i][2]:.8f}\n")

            f.write('  '.join(self.atom_types) + '\n')
            f.write('  '.join(str(x) for x in self.natoms) + '\n')

            if self.selective_dynamics:
                f.write('Selective dynamics\n')

            f.write('Direct\n')

            for i, pos in enumerate(self.positions):
                f.write(f"  {pos[0]:.8f}  {pos[1]:.8f}  {pos[2]:.8f}")
                if self.selective_dynamics:
                    f.write('  T  T  T')
                f.write('\n')

        print(f"POSCAR 已写入: {filename}")

    def to_cartesian(self):
        """转换为笛卡尔坐标"""
        if not self.direct:
            return

        new_positions = np.zeros_like(self.positions)
        for i, pos in enumerate(self.positions):
            new_positions[i] = pos[0] * self.lattice[0] + \
                               pos[1] * self.lattice[1] + \
                               pos[2] * self.lattice[2]

        self.positions = new_positions
        self.direct = False

    def to_direct(self):
        """转换为直接坐标"""
        if self.direct:
            return

        inv_lattice = np.linalg.inv(self.lattice.T)
        new_positions = np.zeros_like(self.positions)

        for i, pos in enumerate(self.positions):
            new_positions[i] = np.dot(inv_lattice, pos)

        self.positions = new_positions
        self.direct = True


class DOSPlotter:
    """态密度绘图工具"""

    def __init__(self, doscar='DOSCAR', outdir='.'):
        self.doscar = doscar
        self.outdir = outdir
        self.energy = None
        self.tdos = None
        self.pdos = None

    def read_doscar(self):
        """读取 DOSCAR 文件"""
        with open(self.doscar, 'r') as f:
            lines = f.readlines()

        nedos = int(lines[5].split()[2])
        e_min = float(lines[5].split()[0])
        e_max = float(lines[5].split()[1])

        self.energy = np.linspace(e_min, e_max, nedos)

        self.tdos = []
        for i in range(nedos):
            parts = lines[6 + i].split()
            self.tdos.append([float(x) for x in parts])

        self.tdos = np.array(self.tdos)

    def plot_tdos(self, filename=None, efermi=0, show=True):
        """绘制总态密度"""
        if self.tdos is None:
            self.read_doscar()

        fig, ax = plt.subplots(figsize=(10, 6))

        energy_shifted = self.energy - efermi

        if self.tdos.shape[1] >= 3:
            ax.fill_between(energy_shifted, self.tdos[:, 1], alpha=0.3)
            ax.plot(energy_shifted, self.tdos[:, 1], 'b-', label='Spin up')
            if self.tdos.shape[1] >= 3:
                ax.fill_between(energy_shifted, -self.tdos[:, 2], alpha=0.3)
                ax.plot(energy_shifted, -self.tdos[:, 2], 'r-', label='Spin down')
        else:
            ax.fill_between(energy_shifted, self.tdos[:, 0], alpha=0.3)
            ax.plot(energy_shifted, self.tdos[:, 0], 'b-', label='Total DOS')

        ax.axvline(x=0, color='k', linestyle='--', linewidth=0.5)
        ax.set_xlabel('Energy (eV)', fontsize=12)
        ax.set_ylabel('DOS (states/eV)', fontsize=12)
        ax.set_xlim(-10, 10)
        ax.set_title('Total Density of States', fontsize=14)
        ax.legend()
        ax.grid(True, alpha=0.3)

        if filename:
            plt.savefig(os.path.join(self.outdir, filename), dpi=150, bbox_inches='tight')

        if show:
            plt.show()

        plt.close()


class BandPlotter:
    """能带结构绘图工具"""

    def __init__(self, vasprun='vasprun.xml', outdir='.'):
        self.vasprun = vasprun
        self.outdir = outdir
        self.eigenvalues = None
        self.kpoints = None
        self.efermi = None

    def read_bands(self):
        """从 vasprun.xml 读取能带数据"""
        import xml.etree.ElementTree as ET

        tree = ET.parse(self.vasprun)
        root = tree.getroot()

        self.efermi = float(root.find('.//i[@name="Efermi"]').text)

        kpoints = root.findall('.//kpoint')
        self.kpoints = []

        for kp in kpoints:
            coords = kp.find('c').text
            self.kpoints.append([float(x) for x in coords.split()])

        self.kpoints = np.array(self.kpoints)

        eigenvalues = root.findall('.//set[@comment="spin1"]')
        self.eigenvalues = []

        for eigenvalues_set in eigenvalues:
            bands = eigenvalues_set.findall('set')
            band_energies = []

            for band in bands:
                energies = band.findall('r')
                band_energies.append([float(e.text.split()[0]) for e in energies])

            self.eigenvalues.append(band_energies)

    def plot_bands(self, kpath_labels=None, filename=None, efermi=None, show=True):
        """绘制能带结构"""
        if self.eigenvalues is None:
            self.read_bands()

        if efermi is None:
            efermi = self.efermi

        fig, ax = plt.subplots(figsize=(12, 6))

        for band_idx, band in enumerate(self.eigenvalues[0]):
            energies = np.array(band) - efermi

            ax.plot(range(len(energies)), energies, 'b-', linewidth=1)

        if kpath_labels:
            for label in kpath_labels:
                ax.axvline(x=label[0], color='k', linestyle='-', linewidth=0.5)
                ax.text(label[0], ax.get_ylim()[1], label[1],
                       ha='center', va='bottom', fontsize=10)

        ax.axhline(y=0, color='k', linestyle='--', linewidth=0.5)
        ax.set_xlabel('K-point index', fontsize=12)
        ax.set_ylabel('Energy (eV)', fontsize=12)
        ax.set_title('Band Structure', fontsize=14)
        ax.grid(True, alpha=0.3)

        if filename:
            plt.savefig(os.path.join(self.outdir, filename), dpi=150, bbox_inches='tight')

        if show:
            plt.show()

        plt.close()


class OUTCARAnalyzer:
    """OUTCAR 分析工具"""

    def __init__(self, outcar='OUTCAR'):
        self.outcar = outcar
        self.energies = []
        self.forces = []
        self.stresses = []
        self.lattice_history = []

    def parse(self):
        """解析 OUTCAR 文件"""
        with open(self.outcar, 'r', errors='ignore') as f:
            content = f.read()

        energy_pattern = r'energy\s+without\s+entropy\s+=\s+([-\d.]+)'
        self.energies = [float(m) for m in re.findall(energy_pattern, content, re.IGNORECASE)]

        forces_pattern = r'total drift\s+:\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)'
        self.forces = [[float(m) for m in match] for match in re.findall(forces_pattern, content)]

    def get_final_energy(self):
        """获取最终能量"""
        if not self.energies:
            self.parse()
        return self.energies[-1] if self.energies else None

    def get_energy_history(self):
        """获取能量收敛历史"""
        if not self.energies:
            self.parse()
        return self.energies

    def plot_convergence(self, filename=None):
        """绘制收敛曲线"""
        if not self.energies:
            self.parse()

        fig, axes = plt.subplots(1, 2, figsize=(12, 4))

        axes[0].plot(self.energies, 'b-', linewidth=2)
        axes[0].set_xlabel(' ionic step', fontsize=11)
        axes[0].set_ylabel('Energy (eV)', fontsize=11)
        axes[0].set_title('Energy Convergence', fontsize=12)
        axes[0].grid(True, alpha=0.3)

        if len(self.energies) > 1:
            energy_diff = np.abs(np.diff(self.energies))
            axes[1].semilogy(energy_diff, 'r-', linewidth=2)
            axes[1].set_xlabel(' ionic step', fontsize=11)
            axes[1].set_ylabel('|ΔE| (eV)', fontsize=11)
            axes[1].set_title('Energy Difference', fontsize=12)
            axes[1].grid(True, alpha=0.3)

        plt.tight_layout()

        if filename:
            plt.savefig(filename, dpi=150, bbox_inches='tight')

        plt.show()
        plt.close()


def main():
    parser = argparse.ArgumentParser(description='VASP 实用工具集')
    subparsers = parser.add_subparsers(dest='command', help='子命令')

    incar_parser = subparsers.add_parser('incar', help='生成 INCAR 文件')
    incar_parser.add_argument('--calc', '-c', default='scf',
                             choices=['scf', 'relax', 'cell-relax', 'bands', 'md'],
                             help='计算类型')
    incar_parser.add_argument('--func', '-f', default='pbe',
                             help='交换关联泛函')
    incar_parser.add_argument('--encut', '-e', type=int, default=520,
                             help='截断能')
    incar_parser.add_argument('--output', '-o', default='INCAR',
                             help='输出文件')

    poscar_parser = subparsers.add_parser('poscar', help='POSCAR 转换')
    poscar_parser.add_argument('--input', '-i', required=True,
                             help='输入 POSCAR 文件')
    poscar_parser.add_argument('--to-cartesian', action='store_true',
                             help='转换为笛卡尔坐标')
    poscar_parser.add_argument('--to-direct', action='store_true',
                             help='转换为直接坐标')
    poscar_parser.add_argument('--output', '-o', default='POSCAR_new',
                             help='输出文件')

    dos_parser = subparsers.add_parser('dos', help='绘制 DOS 图')
    dos_parser.add_argument('--input', '-i', default='DOSCAR',
                          help='DOSCAR 文件')
    dos_parser.add_argument('--output', '-o', default='tdos.png',
                          help='输出图片')
    dos_parser.add_argument('--efermi', '-e', type=float, default=0,
                          help='费米能级')

    args = parser.parse_args()

    if args.command == 'incar':
        generator = INCARGenerator(calculation=args.calc, functional=args.func)
        generator.set_param('ENCUT', args.encut)
        generator.write(args.output)

    elif args.command == 'poscar':
        poscar = POSCARManager(args.input)

        if args.to_cartesian:
            poscar.to_cartesian()
        elif args.to_direct:
            poscar.to_direct()

        poscar.write(args.output)

    elif args.command == 'dos':
        plotter = DOSPlotter(args.input)
        plotter.read_doscar()
        plotter.plot_tdos(filename=args.output, efermi=args.efermi)

    else:
        parser.print_help()


if __name__ == '__main__':
    main()
