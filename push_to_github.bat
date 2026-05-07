@echo off
REM push_to_github.bat
REM 用于将 DFT 教程上传到 GitHub (Windows)

set REPO_URL=https://github.com/haiw201/dft-tutorial.git
set LOCAL_DIR=DFT 入门教程
set BRANCH=main

echo ==========================================
echo DFT 教程 - 上传到 GitHub
echo ==========================================

cd "%LOCAL_DIR%"

if not exist ".git" (
    echo 初始化 Git 仓库...
    git init
    git remote add origin %REPO_URL%
)

git config user.name "haiw201"
git config user.email "haiw201@users.noreply.github.com"

echo 添加文件到 Git...
git add .

echo 提交文件...
git commit -m "Add DFT tutorial content"

echo 推送到 GitHub...
git push -u origin %BRANCH% --force

echo.
echo ==========================================
echo 完成！
echo 请访问: https://github.com/haiw201/dft-tutorial
echo 网站将在几分钟后部署到: https://haiw201.github.io/dft-tutorial/
echo ==========================================
pause
