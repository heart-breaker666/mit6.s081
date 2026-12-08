# Lab 4 · Traps

## 实验介绍

结合 RISC-V 调用约定和 trap 机制，实现内核调用栈回溯，以及由定时器中断驱动的用户态回调，理解执行现场如何保存、转移和恢复。

## 实验要求

- 分析汇编中的函数调用、寄存器和栈帧布局，实现 `backtrace()`。
- 新增 `sigalarm(interval, handler)` 和 `sigreturn()`，周期性执行用户回调，之后继续原程序，并防止回调重入。

## 实现思路

- **栈回溯**：读取 `s0/fp`，沿栈帧中保存的上一层帧指针逐级向上查找，打印返回地址，并在到达栈页边界时结束。
- **定时通知**：在进程结构中记录周期、剩余 tick、回调地址和备份 `trapframe`。用户态时钟中断到期后保存现场，修改 `epc`，让返回用户态时进入回调。
- **恢复执行**：`sigreturn()` 恢复备份现场并清除回调执行标记；回调运行期间不再次覆盖现场，避免嵌套触发。

## 代码入口

[printf.c](kernel/printf.c) · [trap.c](kernel/trap.c) · [sysproc.c](kernel/sysproc.c) · [proc.h](kernel/proc.h)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/traps.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab4-traps/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
