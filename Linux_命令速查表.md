# Linux 命令速查表

**版本**: v1.0
**更新日期**: 2026-05-07

---

## 1. 文件操作

### 基本命令

| 命令 | 说明 | 示例 |
|------|------|------|
| `ls` | 列出文件 | `ls -la` |
| `cd` | 切换目录 | `cd /home/user` |
| `pwd` | 显示当前目录 | `pwd` |
| `mkdir` | 创建目录 | `mkdir calc` |
| `rmdir` | 删除空目录 | `rmdir calc` |

### 文件操作

| 命令 | 说明 | 示例 |
|------|------|------|
| `cp` | 复制文件 | `cp a.txt b.txt` |
| `mv` | 移动/重命名 | `mv a.txt dir/` |
| `rm` | 删除文件 | `rm -rf dir` |
| `cat` | 查看文件内容 | `cat OUTCAR` |
| `less` | 分页查看 | `less OUTCAR` |
| `head` | 查看文件头部 | `head -20 OUTCAR` |
| `tail` | 查看文件尾部 | `tail -50 OUTCAR` |

### 权限管理

| 命令 | 说明 | 示例 |
|------|------|------|
| `chmod` | 修改权限 | `chmod 755 script.sh` |
| `chown` | 修改所有者 | `chown user:group file` |

```bash
# 常见权限
chmod 755 script.sh   # rwxr-xr-x
chmod 644 file.txt    # rw-r--r--
chmod +x script.sh    # 添加执行权限
```

---

## 2. 文本处理

### grep 系列

| 命令 | 说明 | 示例 |
|------|------|------|
| `grep` | 文本搜索 | `grep "TOTEN" OUTCAR` |
| `grep -i` | 忽略大小写 | `grep -i "error" OUTCAR` |
| `grep -c` | 计数 | `grep -c "converged" OUTCAR` |
| `grep -n` | 显示行号 | `grep -n "FORCE" OUTCAR` |
| `grep -v` | 反向搜索 | `grep -v "#" INCAR` |
| `egrep` | 扩展正则 | `egrep "TOTEN|FORCE" OUTCAR` |

### sed 系列

| 命令 | 说明 | 示例 |
|------|------|------|
| `sed` | 文本替换 | `sed 's/old/new/g' file` |
| `sed -i` | 直接修改 | `sed -i 's/a/b/g' file` |
| `sed -n` | 提取行 | `sed -n '10,20p' file` |

```bash
# 替换 ENCUT 值
sed -i 's/ENCUT.*/ENCUT = 500/' INCAR

# 删除空行
sed -i '/^$/d' file

# 提取第 10-20 行
sed -n '10,20p' OUTCAR
```

### awk 系列

| 命令 | 说明 | 示例 |
|------|------|------|
| `awk` | 文本处理 | `awk '{print $1}' file` |
| `awk -F` | 指定分隔符 | `awk -F: '{print $1}'` |
| `awk '/pattern/'` | 模式匹配 | `awk '/TOTEN/ {print}'` |

```bash
# 提取第一列
awk '{print $1}' data.txt

# 提取能量值
awk '/TOTEN/ {print $5}' OUTCAR

# 统计行数
awk 'END {print NR}' file
```

---

## 3. 压缩与解压

| 命令 | 说明 | 示例 |
|------|------|------|
| `tar -cvf` | 创建压缩包 | `tar -cvf files.tar dir` |
| `tar -xvf` | 解压 | `tar -xvf files.tar` |
| `tar -czvf` | gzip 压缩 | `tar -czvf files.tar.gz dir` |
| `tar -xzvf` | gzip 解压 | `tar -xzvf files.tar.gz` |
| `zip` | zip 压缩 | `zip -r files.zip dir` |
| `unzip` | zip 解压 | `unzip files.zip` |

```bash
# 压缩目录
tar -czvf calc.tar.gz calc/

# 解压到指定目录
tar -xzvf calc.tar.gz -C /target/dir/

# 压缩多个文件
tar -czvf all.tar.gz file1 file2 dir/
```

---

## 4. 远程连接

### SSH

| 命令 | 说明 | 示例 |
|------|------|------|
| `ssh` | 远程登录 | `ssh user@host` |
| `ssh -p` | 指定端口 | `ssh -p 2222 user@host` |
| `ssh -i` | 指定密钥 | `ssh -i key.pem user@host` |

```bash
# 标准连接
ssh user@hostname

# 指定端口和密钥
ssh -p 65023 -i ~/.ssh/key_rsa user@hostname

# 远程执行命令
ssh user@host "ls -la"
```

### SCP

| 命令 | 说明 | 示例 |
|------|------|------|
| `scp` | 安全复制 | `scp file user@host:/path` |
| `scp -r` | 复制目录 | `scp -r dir user@host:/path` |
| `scp -P` | 指定端口 | `scp -P 2222 file user@host:` |

```bash
# 上传文件
scp local.txt user@host:/remote/path/

# 下载文件
scp user@host:/remote/file.txt local/

# 上传目录
scp -r local_dir user@host:/remote/path/
```

### Rsync

| 命令 | 说明 | 示例 |
|------|------|------|
| `rsync` | 同步 | `rsync -avz dir/ user@host:/path` |
| `rsync -avz` | 归档显示 | `rsync -avz src/ dst/` |
| `rsync -delete` | 删除目标多余 | `rsync --delete src/ dst/` |

```bash
# 同步目录
rsync -avz --exclude='*.out' calc/ user@host:/remote/calc/

# 显示进度
rsync -avzP src/ user@host:/dst/
```

---

## 5. 作业管理

### SLURM 命令

| 命令 | 说明 | 示例 |
|------|------|------|
| `sbatch` | 提交作业 | `sbatch run.sh` |
| `squeue` | 查看队列 | `squeue -u user` |
| `scancel` | 取消作业 | `scancel 123456` |
| `scontrol` | 作业详情 | `scontrol show job 123456` |
| `sinfo` | 节点信息 | `sinfo -N` |

```bash
# 查看我的作业
squeue -u haiw201

# 查看作业详情
scontrol show job 123456

# 取消作业
scancel 123456

# 取消所有作业
scancel -u haiw201
```

### 作业状态

| 状态 | 含义 |
|------|------|
| `PD` | Pending，等待中 |
| `R` | Running，运行中 |
| `CG` | Completing，完成中 |
| `CD` | Completed，已完成 |
| `F` | Failed，失败 |
| `TO` | Timeout，超时 |

```bash
# 查看运行中的作业
squeue -u user -t R

# 查看预计开始时间
squeue --start -j 123456
```

---

## 6. 进程管理

| 命令 | 说明 | 示例 |
|------|------|------|
| `ps` | 查看进程 | `ps aux` |
| `top` | 动态查看 | `top` |
| `htop` | 交互式 | `htop` |
| `kill` | 终止进程 | `kill 1234` |
| `pkill` | 按名终止 | `pkill vasp` |

```bash
# 查看进程
ps aux | grep vasp

# 强制终止
kill -9 1234

# 按名称终止
pkill -9 vasp
```

---

## 7. 磁盘与内存

| 命令 | 说明 | 示例 |
|------|------|------|
| `df -h` | 磁盘使用 | `df -h /home` |
| `du -sh` | 目录大小 | `du -sh calc/` |
| `free -h` | 内存使用 | `free -h` |

```bash
# 查看当前目录大小
du -sh .

# 查看各子目录大小
du -h --max-depth=1

# 查看内存
free -h
```

---

## 8. 环境模块

| 命令 | 说明 | 示例 |
|------|------|------|
| `module avail` | 可用模块 | `module avail` |
| `module load` | 加载模块 | `module load vasp/6.4.1` |
| `module list` | 已加载 | `module list` |
| `module purge` | 清除所有 | `module purge` |

```bash
# 查看可用软件
module avail

# 加载 VASP
module load vasp/6.4.1

# 加载编译器
module load intel/2023
```

---

## 9. 超算常用路径

### 昆山超算

```bash
# 工作目录
/public/home/haiw201/abacus_work

# 软件目录
/public/home/haiw201/apprepo

# VASP 路径
/public/home/haiw201/apprepo/vasp/6.4.1/vasp_std
```

### 同济超算

```bash
# 工作目录
/home/u11053/zz36

# 软件目录
/share/home/u11053/soft
```

---

## 10. 快捷操作

### 常用快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl+C` | 终止当前命令 |
| `Ctrl+Z` | 挂起当前任务 |
| `Ctrl+D` | 退出终端 |
| `Ctrl+L` | 清屏 |
| `Ctrl+A` | 光标移到行首 |
| `Ctrl+E` | 光标移到行尾 |
| `Ctrl+U` | 删除整行 |
| `Ctrl+K` | 删除光标后 |
| `Tab` | 自动补全 |

### 历史命令

| 命令 | 说明 |
|------|------|
| `history` | 查看历史 |
| `!!` | 执行上一条 |
| `!n` | 执行第 n 条 |
| `Ctrl+R` | 搜索历史 |

---

## 11. 实用脚本模板

### 批量提交作业

```bash
#!/bin/bash
for i in {1..10}; do
    mkdir -p calc_$i
    cd calc_$i
    cp ../INCAR ../POSCAR ../POTCAR .
    sbatch ../run.sh
    cd ..
done
```

### 批量下载结果

```bash
#!/bin/bash
for i in {1..10}; do
    scp -r user@host:/remote/calc_$i/OUT* ./calc_$i/
done
```

### 监控作业

```bash
#!/bin/bash
while true; do
    clear
    squeue -u haiw201
    sleep 10
done
```

---

**提示**: 使用 `man command` 查看命令的完整帮助文档。
