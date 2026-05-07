#!/bin/bash
# push_to_github.sh
# 用于将 DFT 教程上传到 GitHub

# 配置
REPO_URL="https://github.com/haiw201/dft-tutorial.git"
LOCAL_DIR="DFT 入门教程"
BRANCH="main"

echo "=========================================="
echo "DFT 教程 - 上传到 GitHub"
echo "=========================================="

# 检查 git 是否可用
if ! command -v git &> /dev/null; then
    echo "错误: 未找到 git 命令"
    echo "请安装 Git: https://git-scm.com/download"
    exit 1
fi

# 进入教程目录
cd "$LOCAL_DIR"

# 初始化 git（如果需要）
if [ ! -d ".git" ]; then
    echo "初始化 Git 仓库..."
    git init
    git remote add origin "$REPO_URL"
fi

# 配置 Git
git config user.name "haiw201"
git config user.email "haiw201@users.noreply.github.com"

# 添加所有文件
echo "添加文件到 Git..."
git add .

# 提交
echo "提交文件..."
git commit -m "Add DFT tutorial content - $(date +'%Y-%m-%d')"

# 推送
echo "推送到 GitHub..."
git push -u origin $BRANCH --force

echo ""
echo "=========================================="
echo "完成！"
echo "请访问: https://github.com/haiw201/dft-tutorial"
echo "网站将在几分钟后部署到: https://haiw201.github.io/dft-tutorial/"
echo "=========================================="
