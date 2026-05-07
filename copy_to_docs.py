#!/usr/bin/env python3
"""复制课程内容到 docs 目录"""

import os
import shutil
import glob

base_dir = r"F:\20260303ai\abacus-test\DFT 入门教程"
docs_dir = os.path.join(base_dir, "docs")

lesson_dirs = [
    ("第一课", "01", "什么是 DFT"),
    ("第二课", "02", "DFT 基本原理"),
    ("第三课", "03", "DFT 计算流程"),
    ("第四课", "04", "第一个 VASP 计算实战"),
    ("第五课", "05", "结构优化计算"),
    ("第六课", "06", "能带结构计算"),
    ("第七课", "07", "态密度计算"),
    ("第八课", "08", "光学性质计算"),
    ("第九课", "09", "磁性计算"),
    ("第十课", "10", "表面计算"),
    ("第十一课", "11", "缺陷计算"),
    ("第十二课", "12", "分子动力学"),
    ("第十三课", "13", "声子计算"),
    ("第十四课", "14", "热导率计算"),
    ("第十五课", "15", "DFT实战案例分析"),
    ("第十六课", "16", "VASP计算错误排查"),
    ("第十七课", "17", "高性能计算与集群使用"),
    ("第十八课", "18", "高通量计算与自动化"),
    ("第十九课", "19", "机器学习与DFT结合"),
    ("第二十课", "20", "课程总结与展望"),
]

def find_file(dir_path, pattern):
    """在目录中查找匹配的文件"""
    files = glob.glob(os.path.join(dir_path, pattern))
    return files[0] if files else None

def copy_file(src, dst):
    if src and os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"  ✅ {os.path.basename(src)}")
        return True
    else:
        print(f"  ❌ 找不到: {src}")
        return False

def main():
    print("=" * 50)
    print("复制课程内容到 docs 目录")
    print("=" * 50)

    lessons_dir = os.path.join(docs_dir, "lessons")
    exercises_dir = os.path.join(docs_dir, "exercises")
    reference_dir = os.path.join(docs_dir, "reference")

    success_count = 0

    for lesson_name, num, title in lesson_dirs:
        print(f"\n{lesson_name}:")
        src_dir = os.path.join(base_dir, lesson_name)

        lesson_src = find_file(src_dir, "*完整教程.md")
        lesson_dst = os.path.join(lessons_dir, f"{num}_{title}.md")
        if lesson_src:
            shutil.copy2(lesson_src, lesson_dst)
            print(f"  ✅ {os.path.basename(lesson_src)}")
            success_count += 1

        exercise_src = os.path.join(src_dir, "03_练习题.md")
        exercise_dst = os.path.join(exercises_dir, f"{num}.md")
        copy_file(exercise_src, exercise_dst)

    print("\n" + "=" * 50)
    print("复制速查表:")
    print("=" * 50)

    copy_file(os.path.join(base_dir, "VASP_INCAR_参数速查表.md"),
              os.path.join(reference_dir, "incar.md"))
    copy_file(os.path.join(base_dir, "VASP_错误代码速查表.md"),
              os.path.join(reference_dir, "errors.md"))
    copy_file(os.path.join(base_dir, "Linux_命令速查表.md"),
              os.path.join(reference_dir, "linux.md"))

    print("\n" + "=" * 50)
    print(f"完成! 成功复制 {success_count}/20 课")
    print("=" * 50)

if __name__ == "__main__":
    main()
