# MIT 6.S081 · 2020

MIT 6.S081 Operating System Engineering（2020）学习仓库，使用 xv6 的 RISC-V 版本。

仓库地址：<https://github.com/heart-breaker666/mit6.s081>。
本地项目根目录为 `labs`；编译、评分、编辑器配置和 Git 操作都在这个目录中进行。

## 当前进度

- [x] 准备并校验 2020 版 `util` 实验起始代码。
- [x] 验证内核和用户程序编译、QEMU 启动、Shell 的 `echo` 和 `ls`。
- [x] 验证 GDB 连接 QEMU，并在内核 `main()` 停住。
- [x] 配置 VS Code C/C++ 补全、头文件查找和编译数据库生成。
- [x] 验证评分脚本能够启动。
- [x] 完成 Lab util：Unix utilities（五个程序的功能测试全部通过）。
- [x] 完成 Lab syscall：System calls（全部功能测试通过）。
- [x] 完成 Lab pgtbl：Page tables（全部功能测试通过）。
- [x] 完成 Lab traps：Traps（回溯和用户定时通知已实现）。
- [x] 完成 Lab lazy：Lazy allocation（惰性分配已实现）。
- [x] 完成 Lab cow：Copy-on-write fork（用户确认完成）。
- [x] 完成 Lab thread：Multithreading（用户确认完成）。
- [x] 完成 Lab lock：Parallelism/locking（用户确认完成）。
- [x] 实现 Lab fs：File system（符号链接测试通过；完整评分仍有超时）。
- [x] 完成 Lab mmap：Memory-mapped files（用户确认完成）。
- [x] 完成 Lab net：Networking（用户确认完成）。

`util` 分支保存 `sleep`、`pingpong`、`primes`、`find` 和 `xargs` 的实验实现。
`syscall` 分支保存 `trace` 和 `sysinfo` 系统调用的实验实现。
`pgtbl` 分支保存页表打印、每进程内核页表和用户内存映射同步的实现，
`copyin`、`copyinstr` 已接入利用硬件地址转换的新版本。
`traps` 分支保存内核回溯，以及 `sigalarm`、`sigreturn` 用户定时通知的实现，完成提交为 `ec988ae`。
`lazy` 分支保存惰性内存分配实现，完成提交为 `47ed268`。
`codex/cow` 分支保存写时复制实验实现，完成提交为 `3714269`。
`codex/thread` 分支保存用户级线程切换、哈希表分桶锁和线程屏障的实现，完成提交为 `d5d3b27`。
`codex/lock` 分支保存每 CPU 空闲页链表、批量偷取和哈希分桶块缓存的实现，完成提交为 `7071226`。
`codex/fs` 分支保存二级间接块、大文件截断和符号链接的实现，提交为 `4fd1a73`。
已通过 `symlinktest`、符号链接边界测试以及 6 项打开文件、截断和目录相关的 `usertests`。
`bigfile` 和完整 `usertests` 此前均因评分超时而未完成，尚未确认全量通过。
`codex/mmap` 分支保存文件映射、缺页加载、解除映射及共享映射写回的实现，
用户于 2026-12-01 确认完成，完成提交为 `2ce36b9`。本次按用户要求直接提交，未重新运行功能测试或评分。
起始代码来自 2020 年官方 `upstream/mmap`（`82bc3d5`）。
实验说明：<https://pdos.csail.mit.edu/6.S081/2020/labs/mmap.html>。
`codex/net` 分支保存 E1000 网卡发送、接收及数据包缓冲区管理的实现，
用户于 2026-12-07 确认完成。本次直接提交现有实现，未重新运行功能测试或评分。
起始代码来自 2020 年官方 `upstream/net`（`8c336ca`），保留本地编辑器、GDB 配置和学习技能。
实验说明：<https://pdos.csail.mit.edu/6.S081/2020/labs/net.html>。

## 项目结构

```text
.
├── kernel/                         # xv6 内核
├── user/                           # xv6 用户程序
├── mkfs/                           # 文件系统镜像生成工具
├── conf/lab.mk                     # 当前实验：LAB=net
├── .vscode/                        # VS Code 配置、扩展建议和任务
├── .tools/bin/python               # Python 3 兼容入口
├── scripts/generate_compile_commands.py
├── env.sh                          # 可选的终端环境配置
├── Makefile
├── README                          # 上游 xv6 原始说明
└── README.md                       # 本项目学习与使用说明
```

## 开发环境

以下工具已在本地验证：

| 工具 | 版本 |
| --- | --- |
| 系统 | Ubuntu 20.04.6 LTS / x86_64 |
| QEMU | 5.1.0 |
| RISC-V GCC | 9.4.0，`riscv64-linux-gnu-gcc` |
| RISC-V Binutils | 2.34 |
| GDB | 9.2，`gdb-multiarch` |
| GNU Make | 4.2.1 |
| Python | 3.8.10 |
| Perl | 5.30.0 |
| Git | 2.25.1 |

2020 年官方工具说明使用 QEMU 5.1、GDB 8.3 及 RISC-V GCC/Binutils。
当前环境实际调用 `/usr/local/bin/qemu-system-riscv64` 5.1.0。
可用 `command -v qemu-system-riscv64` 和 `qemu-system-riscv64 --version` 检查。

## 开始实验

首次克隆后，在仓库根目录执行：

```bash
git switch codex/net
source env.sh
python3 scripts/generate_compile_commands.py
make qemu
```

看到 `init: starting sh` 和 `$` 后即可使用 xv6 Shell。
退出 QEMU：先按 **Ctrl+A**，松开后再按 **X**。

`env.sh` 为当前终端提供指向 Python 3 的 `python` 命令，兼容 2020 年评分脚本。
如果系统已经有正常的 `python` 命令，可以不加载该脚本。

## VS Code 补全与跳转

通过 Remote SSH 打开本仓库根目录，并在远程端安装 Microsoft C/C++ 扩展。
`.vscode/settings.json` 已启用 IntelliSense，指定 RISC-V 编译器及 xv6 的头文件路径。
首次打开后可运行 `Developer: Reload Window` 重载编辑器。

新增源文件、修改 Makefile、切换实验分支或移动项目位置后，重新生成编译数据库：

```bash
python3 scripts/generate_compile_commands.py
```

也可以通过 VS Code 的 `Tasks: Run Task` 运行 `xv6: Refresh IntelliSense database`。
该脚本读取 Makefile 的预演输出，不编译程序。生成的 `compile_commands.json`
包含本机绝对路径，因此不提交到 Git。

## 调试

两个终端都进入本仓库根目录。第一个终端启动 QEMU（初学时用单核方便跟踪）：

```bash
make CPUS=1 qemu-gdb
```

### 调试用户程序

第二个终端执行：

```bash
make gdb PROG=echo
```

然后在第一个终端的 xv6 Shell 中输入 `echo`，GDB 就会停在该程序的
`main` 入口。之后照常使用 `n`、`s`、`si`、`p`、`bt` 和 `c`。

指定指令地址，或者直接停在 `write` 的 `ecall`：

```bash
make gdb PROG=echo BREAK=0x8
make gdb PROG=sh BREAK=write:ecall
```

每次只运行一条 `make gdb` 命令。`BREAK` 也支持 `main+8`、`sleep`
这样的函数加偏移或函数名。函数必须属于指定的用户程序；内核函数如
`sys_sleep` 使用下文的内核调试方式。

调试器会从对应 ELF 自动查找地址，设置兼容压缩指令的 QEMU 硬件辅助断点，并等待
目标程序成功 `exec` 后按页表匹配进程，避免误停到其他程序的相同地址。
自动加载对应的用户符号，同时保留内核符号。
无需手动更换 `file` 或设置压缩断点选项。

断点需要在目标程序启动前设置。如果 Shell 已经启动，再设置 Shell 的断点后，
在 xv6 中输入 `sh` 启动一个新的 Shell 即可。

已经处于 GDB 中时，按 Ctrl+C 暂停，然后可以直接添加断点：

```gdb
ubreak echo 0x8
ubreak sh write:ecall
info breakpoints
continue
```

在 xv6 终端运行对应程序；用 `delete 编号` 或 `disable 编号` 管理断点。
`help ubreak` 查看帮助。程序名使用 xv6 中的名称，如 `echo`，不加 `user/_`。
这一辅助命令匹配目标程序的后续 `exec`，不会自动跟踪其未经过 `exec` 的 fork 子进程。
目标程序已经被辅助命令跟踪后，可以在暂停时继续为它添加断点。

### 调试内核

第二个终端执行：

```bash
make gdb
```

常用 GDB 命令：

```gdb
break main
continue
info registers
backtrace
```

`.gdbinit` 由 Makefile 生成；调试端口可用 `make -s print-gdbport` 查询。
默认使用 `gdb-multiarch`，可通过 `make gdb GDB=riscv64-linux-gnu-gdb` 更换。
`.gdbinit` 会加载 `scripts/xv6-gdb.py`，需要带 Python 支持的 GDB。
修改代码后，应退出旧的 GDB 和 QEMU，再重新运行两个启动命令，确保调试符号与镜像一致。
受限运行环境需要允许 QEMU 和调试器创建并连接本地套接字。

## 评分

```bash
source env.sh
make grade
```

只测试某项功能：

```bash
python3 ./grade-lab-net nettest
```

`util` 分支于 2026-11-02 通过全部测试，得分 **100/100**，用时 4 小时。
`syscall` 分支通过全部功能测试，得分 **34/35**；缺少记录实际用时的
`time.txt`，因此未获得用时记录的 1 分。
`pgtbl` 于 2026-11-11 完成功能验证：`pte printout`、`count copyin` 通过，
已有完整 `usertests` 日志显示 `ALL TESTS PASSED`。
尚未提供 `answers-pgtbl.txt` 和记录实际用时的 `time.txt`，因此不记录完整评分通过。
`traps` 于 2026-11-19 完成功能验证：`backtrace test`、`alarmtest` 的
`test0`、`test1`、`test2` 均通过，完整 `usertests` 输出 `ALL TESTS PASSED`。
`lazy` 于 2026-11-23 完成功能验证：`lazytests` 和完整 `usertests` 均通过，
`make grade` 得分 **118/119**；仅缺少记录实际用时的 `time.txt`，未获得用时记录的 1 分。
`cow` 于 2026-11-24 由用户确认完成，完成提交为 `3714269`；按用户要求未重复运行检查或测试。
`thread` 于 2026-11-25 由用户确认完成，完成提交为 `d5d3b27`；按要求直接提交，未重新运行功能测试或评分。
起始代码来自官方 `upstream/thread`（`023d4a1`），保留本地开发工具和 GDB 配置。
`lock` 起始代码来自官方 `upstream/lock`（`a4eaf20`），保留本地开发工具和 GDB 配置。
`lock` 于 2026-11-28 由用户确认完成，完成提交为 `7071226`。已通过 `make qemu` 启动默认 3 核 xv6，
在 Shell 中运行 `bcachetest`，结果为 `tot=5`、`test0: OK`、`test1 OK`。
本次按用户要求直接保存并切换下一实验，未重新运行测试或评分，不记录完整评分通过。
`fs` 起始代码来自官方 `upstream/fs`（`74a81c6`），保留本地开发工具和 GDB 配置。
`mmap` 于 2026-12-01 由用户确认完成，完成提交为 `2ce36b9`；按要求直接提交并切换下一实验，
未重新运行功能测试或评分，不记录完整评分通过。
`net` 于 2026-12-07 由用户确认完成；本次直接提交现有实现，未重新运行测试或评分，不记录完整评分通过。
起始代码来自官方 `upstream/net`（`8c336ca`）。
运行评分前请退出此前启动的 QEMU，避免磁盘镜像或调试端口被占用。

## 分支与远程仓库

- `main`：项目初始化与开发环境基线。
- `util`：第一个实验的实现和评分记录。
- `syscall`：第二个实验的实现和评分记录，完成提交为 `d23ab28`。
- `pgtbl`：第三个实验的完成分支，保存页表实验实现；起始代码从 `main` 应用
  官方 `upstream/util` 到 `upstream/pgtbl`（`773d70b`）的差异建立，完成提交为 `6c79a94`。
- `traps`：第四个实验的完成分支，保存回溯和用户定时通知实现；起始代码从 `main` 应用官方 `upstream/util` 到
  `upstream/traps`（`2455162`）的差异建立，保留本地开发工具配置、协作约定和
  `_entry` 全局符号导出修正。
- `lazy`：第五个实验的完成分支，保存惰性内存分配实现；起始代码从 `main` 应用官方 `upstream/util` 到
  `upstream/lazy`（`b34ddc9`）的差异建立，保留开发工具、协作约定、学习路线技能和
  `_entry` 全局符号导出修正。
- `codex/cow`：第六个实验的完成分支，以不含实验解答的 `6af1382` 为基底，应用官方
  `upstream/lazy` 到 `upstream/cow`（`f7e8bfc`）的差异，保留本地开发工具、协作约定、
  学习路线技能和 `_entry` 全局符号导出修正。
- `codex/thread`：第七个实验的完成分支，保存用户级线程切换、哈希表分桶锁和线程屏障的实现。
  起始代码从不含实验解答的 `552d0fa` 建立，应用官方
  `upstream/cow` 到 `upstream/thread`（`023d4a1`）的差异，保留开发工具、协作约定、
  学习路线技能和 `_entry` 全局符号导出修正；完成提交为 `d5d3b27`。
- `codex/lock`：第八个实验的完成分支，保存每 CPU 内存分配和哈希分桶块缓存的实现，完成提交为 `7071226`。
  起始代码从不含实验解答的 thread 起始提交 `1804964` 建立，应用官方
  `upstream/thread` 到 `upstream/lock`（`a4eaf20`）的差异，保留开发工具、协作约定、
  学习路线技能和 `_entry` 全局符号导出修正。
- `codex/fs`：第九个实验的工作分支，从不含实验解答的 lock 起始提交 `718b6a5` 建立，应用官方
  `upstream/lock` 到 `upstream/fs`（`74a81c6`）的差异，保留开发工具、协作约定、学习路线技能和 GDB 配置。
- `codex/mmap`：第十个实验的完成分支，保存文件映射及解除映射的实现，完成提交为 `2ce36b9`。
  起始提交为 `04ab70a`，对应官方 `upstream/mmap`（`82bc3d5`），保留本地开发工具和 GDB 配置。
- `codex/net`：第十一个实验的完成分支，保存 E1000 网卡发送和接收驱动的实现。
  从不含实验解答的 mmap 起始提交 `04ab70a` 建立，
  应用官方 `upstream/mmap` 到 `upstream/net`（`8c336ca`）的差异，保留本地开发工具和 GDB 配置。
- `origin`：自己的学习仓库，`https://github.com/heart-breaker666/mit6.s081.git`。
- `upstream`：MIT 官方课程仓库，`git://g.csail.mit.edu/xv6-labs-2020`。

本地额外保留 `mit-util-2020` 分支，用于核对 MIT 原始起始代码。
实验基线使用 2020 版官方源码；本地已有 `upstream/pgtbl`、`upstream/traps` 等远程跟踪分支。
可通过 `git fetch upstream` 更新课程分支。
全新克隆本仓库时，可以执行 `git remote add upstream git://g.csail.mit.edu/xv6-labs-2020`
添加上游地址。

终端中的 GitHub 克隆和推送需要本机已配置 SSH 或 HTTPS 身份认证。

## 源码来源

MIT 官方下载在准备环境时无法连接，因此从公开镜像
[cccriscv/xv6-labs-2020](https://github.com/cccriscv/xv6-labs-2020) 读取源码，并与
[silvermagic/xv6-labs-2020](https://github.com/silvermagic/xv6-labs-2020) 中的同一提交交叉核对。

- 原始提交：`40db4f085bf3b28df45858ff8bbf084743b2c03c`。
- 提交日期：2020-09-02；说明：`wfi to save CPU time on Athena`。
- 原始源码树：`27e5dd42f930699127c6fd86e40db006383588dc`。
- 准备时，80 个原始文件、目录树和提交对象均通过 Git 对象哈希校验。

项目说明、编辑器设置和辅助脚本在该源码基线上增加。原始许可证保留于 `LICENSE`。

## 课程资料

- [6.S081 2020 课程主页](https://pdos.csail.mit.edu/6.S081/2020/)
- [2020 课程安排](https://pdos.csail.mit.edu/6.S081/2020/schedule.html)
- [官方环境要求](https://pdos.csail.mit.edu/6.S081/2020/tools.html)
- [Lab util](https://pdos.csail.mit.edu/6.S081/2020/labs/util.html)
- [Lab syscall](https://pdos.csail.mit.edu/6.S081/2020/labs/syscall.html)
- [Lab pgtbl](https://pdos.csail.mit.edu/6.S081/2020/labs/pgtbl.html)
- [Lab traps](https://pdos.csail.mit.edu/6.S081/2020/labs/traps.html)
- [Lab lazy](https://pdos.csail.mit.edu/6.S081/2020/labs/lazy.html)
- [Lab cow](https://pdos.csail.mit.edu/6.S081/2020/labs/cow.html)
- [Lab thread](https://pdos.csail.mit.edu/6.S081/2020/labs/thread.html)
- [Lab lock](https://pdos.csail.mit.edu/6.S081/2020/labs/lock.html)
- [Lab fs](https://pdos.csail.mit.edu/6.S081/2020/labs/fs.html)
- [Lab mmap](https://pdos.csail.mit.edu/6.S081/2020/labs/mmap.html)
- [Lab net](https://pdos.csail.mit.edu/6.S081/2020/labs/net.html)
- [2020 英文教材 rev1](https://pdos.csail.mit.edu/6.S081/2020/xv6/book-riscv-rev1.pdf)
- [中文教材校对版](https://github.com/zhenyu-zang/xv6-riscv-book-Chinese)
