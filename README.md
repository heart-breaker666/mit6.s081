# Lab 1 · Unix utilities

## 实验介绍

在 xv6 RISC-V 上实现五个 Unix 用户程序，通过实际使用系统调用，串起进程创建、管道通信、目录遍历和程序执行的流程。

## 实验要求

实现 `sleep`、`pingpong`、`primes`、`find` 和 `xargs`，分别完成定时等待、父子进程通信、管道素数筛、按文件名查找，以及将标准输入转换为命令参数。

## 实现思路

- **sleep**：解析等待的 tick 数，检查参数后调用内核提供的 `sleep()`。
- **pingpong**：用 `fork()` 创建父子进程，通过两条单向管道交换字节，并输出各自的进程号。
- **primes**：将 2～35 输入管道链，每个进程输出遇到的第一个素数，过滤它的倍数，再把剩余数字交给下一进程；关闭不用的管道端，并逐级等待子进程结束。
- **find**：读取目录项并递归遍历子目录，跳过 `.`、`..`，对匹配文件名的路径进行输出。
- **xargs**：用字符缓冲区和指针数组整理输入参数，追加到原命令参数后，通过 `fork()`、`exec()` 启动命令，最后用 `wait()` 回收子进程。

## 代码入口

[sleep.c](user/sleep.c) · [pingpong.c](user/pingpong.c) · [primes.c](user/primes.c) · [find.c](user/find.c) · [xargs.c](user/xargs.c)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/util.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab1-unix-utilities/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
