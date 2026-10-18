# history

科研工作记录仓库：代码、论文源文件、分析脚本与笔记的版本管理。

## 目录约定（建议）

```
history/
├─ code/          # 分析脚本、仿真脚本
├─ paper/         # LaTeX / Word 源文件
├─ figures/       # 画图脚本与生成图（脚本进仓库，大图可选）
├─ notes/         # 文献笔记、实验记录
└─ data/          # 原始数据（默认被 .gitignore 排除）
```

## 常用命令

```powershell
git status                     # 看当前改动
git add .                      # 暂存全部改动
git commit -m "说明这次的改动"   # 存档
git push                       # 推送到 GitHub
git log --oneline              # 查看历史存档点
git checkout <提交号> -- 文件   # 把某个文件恢复到历史版本
```

## 注意

- 大文件（仿真结果、数据集、PDF 大图）不要进仓库，`data/raw/` 默认已排除
- 提交信息写清楚「改了什么、为什么」，半年后的自己会感谢你
