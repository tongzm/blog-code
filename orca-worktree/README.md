# 两个任务同时改配置，怎样避免互相覆盖

这是 Orca 工作树原理的 Git 实验，未运行 Orca 客户端。使用 Bash 5.2.37、Git 2.47.3 和系统自带的 mktemp、cat，无需额外安装包。

在本目录运行 `bash demo.sh`。脚本创建临时仓库，初始 timeout.txt 为 30。单目录先写 5 再写 60，只留下 60。还原后分别在 fast 和 slow 工作树写入 5 和 60，主目录仍为 30。只在 fast 暂存文件；slow 的普通差异列出 timeout.txt，最后的暂存差异没有输出。两棵工作树仍共享仓库历史，合并时仍可能冲突。

对照 output.txt，第一行的临时目录每次不同。检查完后只清理该次打印的实验目录。

参考：[Orca](https://github.com/stablyai/orca) · [工作树说明](https://orca.dev/docs/model/worktrees) · [Git 文档](https://git-scm.com/docs/git-worktree)
