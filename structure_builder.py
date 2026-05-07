#!/usr/bin/env python3
"""
常见晶体结构 POSCAR 生成器

支持:
- 简单立方 (SC)
- 体心立方 (BCC)
- 面心立方 (FCC)
- 闪锌矿 (Zincblende)
- 纤锌矿 (Wurtzite)
- NaCl 结构
- CsCl 结构
- 六方密排 (HCP)
- 金刚石 (Diamond)

Author: AI Assistant
Date: 2026-05-06
"""

import numpy as np
import argparse


class StructureBuilder:
    """晶体结构构建器"""

    def __init__(self, name, lattice_constant):
        self.name = name
        self.a = lattice_constant
        self.b = None
        self.c = None
        self.alpha = 90
        self.beta = 90
        self.gamma = 90
        self.positions = []
        self.atom_types = []
        self.natoms = []

    def add_atom(self, atom_type, x, y, z, selective=None):
        """添加原子"""
        self.positions.append([x, y, z])
        if atom_type not in self.atom_types:
            self.atom_types.append(atom_type)
            self.natoms.append(0)
        idx = self.atom_types.index(atom_type)
        self.natoms[idx] += 1

    def sc(self):
        """简单立方"""
        self.add_atom(self.name, 0, 0, 0)
        return self

    def bcc(self):
        """体心立方"""
        self.add_atom(self.name, 0, 0, 0)
        self.add_atom(self.name, 0.5, 0.5, 0.5)
        return self

    def fcc(self):
        """面心立方"""
        self.add_atom(self.name, 0, 0, 0)
        self.add_atom(self.name, 0, 0.5, 0.5)
        self.add_atom(self.name, 0.5, 0, 0.5)
        self.add_atom(self.name, 0.5, 0.5, 0)
        return self

    def diamond(self):
        """金刚石结构"""
        self.add_atom(self.name, 0, 0, 0)
        self.add_atom(self.name, 0, 0.5, 0.5)
        self.add_atom(self.name, 0.5, 0, 0.5)
        self.add_atom(self.name, 0.5, 0.5, 0)
        self.add_atom(self.name, 0.25, 0.25, 0.25)
        self.add_atom(self.name, 0.25, 0.75, 0.75)
        self.add_atom(self.name, 0.75, 0.25, 0.75)
        self.add_atom(self.name, 0.75, 0.75, 0.25)
        return self

    def zincblende(self, element1='Ga', element2='As'):
        """闪锌矿结构 (GaAs, ZnS, etc.)"""
        self.atom_types = [element1, element2]
        self.natoms = [0, 0]

        self.add_atom(element1, 0, 0, 0)
        self.add_atom(element1, 0, 0.5, 0.5)
        self.add_atom(element1, 0.5, 0, 0.5)
        self.add_atom(element1, 0.5, 0.5, 0)

        self.add_atom(element2, 0.25, 0.25, 0.25)
        self.add_atom(element2, 0.25, 0.75, 0.75)
        self.add_atom(element2, 0.75, 0.25, 0.75)
        self.add_atom(element2, 0.75, 0.75, 0.25)
        return self

    def wurtzite(self, element1='Zn', element2='O'):
        """纤锌矿结构 (ZnO, etc.)"""
        self.atom_types = [element1, element2]
        self.natoms = [0, 0]

        u = 0.5

        self.add_atom(element1, 0, 0, 0)
        self.add_atom(element1, 1/3, 2/3, 0.5)
        self.add_atom(element1, 2/3, 1/3, u)
        self.add_atom(element1, 1/3, 2/3, 0.5 + u)

        self.add_atom(element2, 0, 0, u)
        self.add_atom(element2, 1/3, 2/3, 0.5 + u)
        self.add_atom(element2, 2/3, 1/3, 0)
        self.add_atom(element2, 1/3, 2/3, 0.5)
        return self

    def nacl(self, element1='Na', element2='Cl'):
        """NaCl 岩盐结构"""
        self.atom_types = [element1, element2]
        self.natoms = [0, 0]

        self.add_atom(element1, 0, 0, 0)
        self.add_atom(element1, 0, 0.5, 0.5)
        self.add_atom(element1, 0.5, 0, 0.5)
        self.add_atom(element1, 0.5, 0.5, 0)

        self.add_atom(element2, 0.5, 0.5, 0.5)
        self.add_atom(element2, 0.5, 0, 0)
        self.add_atom(element2, 0, 0.5, 0)
        self.add_atom(element2, 0, 0, 0.5)
        return self

    def cscl(self, element1='Cs', element2='Cl'):
        """CsCl 结构"""
        self.atom_types = [element1, element2]
        self.natoms = [0, 0]

        self.add_atom(element1, 0, 0, 0)
        self.add_atom(element2, 0.5, 0.5, 0.5)
        return self

    def hcp(self, element='Mg'):
        """六方密排结构"""
        self.atom_types = [element]
        self.natoms = [0]

        self.c = self.a * np.sqrt(8/3)

        self.add_atom(element, 0, 0, 0)
        self.add_atom(element, 1/3, 2/3, 0.5)
        return self

    def perovskite(self, a=None, element_a='Ca', element_b='Ti', element_o='O'):
        """钙钛矿结构 ABO3"""
        if a:
            self.a = a

        self.atom_types = [element_a, element_b, element_o]
        self.natoms = [0, 0, 0]

        self.add_atom(element_a, 0, 0, 0)
        self.add_atom(element_a, 0.5, 0.5, 0.5)

        self.add_atom(element_b, 0.5, 0, 0)
        self.add_atom(element_b, 0, 0.5, 0)
        self.add_atom(element_b, 0, 0, 0.5)
        self.add_atom(element_b, 0.5, 0.5, 0)

        self.add_atom(element_o, 0.5, 0, 0.5)
        self.add_atom(element_o, 0, 0.5, 0.5)
        self.add_atom(element_o, 0.5, 0.5, 0)
        self.add_atom(element_o, 0.5, 0.5, 0)
        self.add_atom(element_o, 0.5, 0, 0.5)
        self.add_atom(element_o, 0, 0.5, 0.5)

        return self

    def pbtio3(self):
        """PbTiO3 钙钛矿"""
        self.atom_types = ['Pb', 'Ti', 'O']
        self.natoms = [0, 0, 0]

        self.a = 3.97
        self.c = 4.06

        self.add_atom('Pb', 0, 0, 0)
        self.add_atom('Pb', 0.5, 0.5, 0.5)

        self.add_atom('Ti', 0.5, 0, 0)
        self.add_atom('Ti', 0, 0.5, 0)
        self.add_atom('Ti', 0, 0, 0.5)
        self.add_atom('Ti', 0.5, 0.5, 0)

        self.add_atom('O', 0.5, 0, 0.5)
        self.add_atom('O', 0, 0.5, 0.5)
        self.add_atom('O', 0.5, 0.5, 0)
        self.add_atom('O', 0.5, 0.5, 0)
        self.add_atom('O', 0.5, 0, 0.5)
        self.add_atom('O', 0, 0.5, 0.5)

        return self

    def get_lattice(self):
        """获取晶格向量"""
        if self.name in ['hcp', 'wurtzite']:
            a = self.a
            c = self.c if self.c else a * np.sqrt(8/3)

            return np.array([
                [a, 0, 0],
                [-a/2, a*np.sqrt(3)/2, 0],
                [0, 0, c]
            ])
        else:
            return np.array([
                [self.a, 0, 0],
                [0, self.a, 0],
                [0, 0, self.a]
            ])

    def write_poscar(self, filename='POSCAR'):
        """写入 POSCAR 文件"""
        lattice = self.get_lattice()

        with open(filename, 'w', encoding='utf-8', newline='\n') as f:
            f.write(f"{self.name} - {self.__class__.__name__}\n")
            f.write(f"1.0\n")

            for i in range(3):
                f.write(f"  {lattice[i][0]:.8f}  {lattice[i][1]:.8f}  {lattice[i][2]:.8f}\n")

            f.write('  '.join(self.atom_types) + '\n')
            f.write('  '.join(str(x) for x in self.natoms) + '\n')
            f.write('Direct\n')

            for pos in self.positions:
                f.write(f"  {pos[0]:.8f}  {pos[1]:.8f}  {pos[2]:.8f}\n")

        print(f"POSCAR 已写入: {filename}")

    def __str__(self):
        return f"{self.name} ({self.__class__.__name__})"


def main():
    parser = argparse.ArgumentParser(description='晶体结构 POSCAR 生成器')
    parser.add_argument('--struct', '-s', required=True,
                       choices=['sc', 'bcc', 'fcc', 'diamond', 'zincblende',
                               'wurtzite', 'nacl', 'cscl', 'hcp', 'perovskite', 'pbtio3'],
                       help='晶体结构类型')
    parser.add_argument('--a', '-a', type=float, default=3.0,
                       help='晶格常数 a (Angstrom)')
    parser.add_argument('--c', '-c', type=float,
                       help='晶格常数 c (Angstrom, 用于六方结构)')
    parser.add_argument('--element1', '-e1', default='Si',
                       help='元素1')
    parser.add_argument('--element2', '-e2', default='Ge',
                       help='元素2 (用于二元化合物)')
    parser.add_argument('--element3', '-e3', default='O',
                       help='元素3 (用于钙钛矿)')
    parser.add_argument('--output', '-o', default='POSCAR',
                       help='输出文件')

    args = parser.parse_args()

    if args.struct == 'sc':
        builder = StructureBuilder('Simple Cubic', args.a).sc()
    elif args.struct == 'bcc':
        builder = StructureBuilder('BCC', args.a).bcc()
    elif args.struct == 'fcc':
        builder = StructureBuilder('FCC', args.a).fcc()
    elif args.struct == 'diamond':
        builder = StructureBuilder('Diamond', args.a).diamond()
    elif args.struct == 'zincblende':
        builder = StructureBuilder('Zincblende', args.a).zincblende(args.element1, args.element2)
    elif args.struct == 'wurtzite':
        builder = StructureBuilder('Wurtzite', args.a)
        builder.c = args.c if args.c else args.a * np.sqrt(8/3)
        builder.wurtzite(args.element1, args.element2)
    elif args.struct == 'nacl':
        builder = StructureBuilder('NaCl', args.a).nacl(args.element1, args.element2)
    elif args.struct == 'cscl':
        builder = StructureBuilder('CsCl', args.a).cscl(args.element1, args.element2)
    elif args.struct == 'hcp':
        builder = StructureBuilder('HCP', args.a)
        builder.c = args.c if args.c else args.a * np.sqrt(8/3)
        builder.hcp(args.element1)
    elif args.struct == 'perovskite':
        builder = StructureBuilder('Perovskite', args.a).perovskite(
            a=args.a, element_a=args.element1, element_b=args.element2, element_o=args.element3)
    elif args.struct == 'pbtio3':
        builder = StructureBuilder('PbTiO3', 3.97).pbtio3()

    builder.write_poscar(args.output)


if __name__ == '__main__':
    main()
