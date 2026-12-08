# Lab 2 · System calls

## 实验介绍

扩展 xv6 的系统调用接口，实现按进程控制的调用跟踪和系统信息查询，打通用户态入口、内核分发、参数获取与结果回传的路径。

## 实验要求

- 新增 `trace(mask)`，按位选择需要跟踪的系统调用，输出进程号、调用名和返回值；跟踪设置由子进程继承。
- 新增 `sysinfo()`，向用户程序返回空闲内存字节数和非 `UNUSED` 状态的进程数。

## 实现思路

- **调用接入**：补齐用户声明、`ecall` 跳板、系统调用编号和内核函数表，使新增接口进入统一的 `syscall()` 分发流程。
- **trace**：在 `struct proc` 中保存跟踪掩码，`fork()` 时复制给子进程；在系统调用执行后检查对应位，并通过名称表输出返回值。
- **sysinfo**：加锁遍历空闲页链表统计内存，遍历进程表统计已使用的进程槽位，将结果装入结构体后用 `copyout()` 写回用户地址空间。

## 代码入口

[syscall.c](kernel/syscall.c) · [sysproc.c](kernel/sysproc.c) · [proc.c](kernel/proc.c) · [kalloc.c](kernel/kalloc.c) · [usys.pl](user/usys.pl)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/syscall.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab2-system-calls/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
